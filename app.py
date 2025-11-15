import streamlit as st
import pandas as pd
import joblib
import numpy as np

# Loading the full prediction pipeline and auxiliary files
full_pipeline = joblib.load('full_prediction_pipeline.joblib')
scaler = joblib.load('scaler.joblib') # Still needed for inverse transform of Price
categorical_unique_values = joblib.load('categorical_unique_values.joblib')

numeric_cols_for_full_scaler = ['Rooms', 'Price', 'Distance', 'Postcode', 'Bedroom2', 'Bathroom', 'Car', 'Landsize', 'BuildingArea', 'YearBuilt', 'Lattitude', 'Longtitude', 'Propertycount']

st.title('Melbourne Property Price Predictor')
st.write('Enter property details to get a price prediction.')

# Input fields for numerical features
rooms = st.slider('Number of Rooms', 1, 10, 3)
distance = st.slider('Distance from CBD (km)', 0.0, 50.0, 10.0)
postcode = st.number_input('Postcode', min_value=3000, max_value=4000, value=3101)
bedroom2 = st.slider('Number of Bedrooms (Bedroom2)', 0, 10, 3)
bathroom = st.slider('Number of Bathrooms', 0, 5, 1)
car = st.slider('Number of Car Spaces', 0, 10, 1)
landsize = st.number_input('Land Size (sqm)', min_value=0.0, value=500.0)
building_area = st.number_input('Building Area (sqm)', min_value=0.0, value=150.0)
year_built = st.slider('Year Built', 1850, 2024, 1970)
lattitude = st.number_input('Latitude', min_value=-90.0, max_value=90.0, value=-37.8)
longtitude = st.number_input('Longtitude', min_value=-180.0, max_value=180.0, value=144.9)
property_count = st.number_input('Property Count in Suburb', min_value=0, value=7000)

# Input fields for categorical features
property_type = st.selectbox('Property Type', options=categorical_unique_values['Type'])
method = st.selectbox('Method of Sale', options=categorical_unique_values['Method'])
regionname = st.selectbox('Region Name', options=categorical_unique_values['Regionname'])
council_area = st.selectbox('Council Area', options=categorical_unique_values['CouncilArea'])

if st.button('Predict Price'):
    input_data = pd.DataFrame({
        'Rooms': [float(rooms)],
        'Distance': [float(distance)],
        'Bedroom2': [float(bedroom2)],
        'Bathroom': [float(bathroom)],
        'Car': [float(car)],
        'Landsize': [float(landsize)],
        'BuildingArea': [float(building_area)],
        'YearBuilt': [float(year_built)],
        'Lattitude': [float(lattitude)],
        'Longtitude': [float(longtitude)],
        'Propertycount': [float(property_count)],
        'Type': [property_type],
        'Method': [method],
        'Regionname': [regionname],
        'CouncilArea': [council_area]
    })

    # Making prediction using the full pipeline
    prediction_scaled = full_pipeline.predict(input_data)

    # Inverse transforming the prediction for 'Price'
    dummy_inverse_df = pd.DataFrame(0, index=[0], columns=numeric_cols_for_full_scaler)

    # Populating the dummy DataFrame with the predicted scaled price and other user inputs for inverse scaling
    price_col_index = numeric_cols_for_full_scaler.index('Price')
    dummy_inverse_df.iloc[0, price_col_index] = prediction_scaled[0]

    # Populating other numerical features that the scaler was fitted on

    if 'Postcode' in numeric_cols_for_full_scaler:
        postcode_col_index = numeric_cols_for_full_scaler.index('Postcode')
        dummy_inverse_df.iloc[0, postcode_col_index] = float(postcode)

    # Inverse transforming the dummy array
    original_scale_data = scaler.inverse_transform(dummy_inverse_df)
    predicted_price = original_scale_data[0, price_col_index]

    st.success(f'Predicted Property Price: ${predicted_price:,.2f}')
