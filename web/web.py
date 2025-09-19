import streamlit as st 
import joblib
import pandas as pd

encode=joblib.load('./saved/encode.pkl')

model=joblib.load('./saved/model.pkl')


st.title('Tele - Customer Churn Prediction')

gender=st.selectbox('Enter your Gender :',('Female','Male'))

options={'Yes':0,'No':1}
senior_citizen=st.selectbox('Are you senior citizen ?',list(options.keys()))
seni_citiz=options[senior_citizen]

partner=st.selectbox('Do you have Partner ?',('Yes','No'))

dependent=st.selectbox('Are you dependent ?',('No','Yes'))

tenure=st.slider('How much tenure?',0,100,10)

phone_service=st.selectbox('Do you use phone service ?',('No','Yes'))

multi_line=st.selectbox('Do you use multiple lines ?',('No phone service','No','Yes'))

internet_service=st.selectbox('Which internet service do you use ?',('DSL','Fiber optic','No'))

online_security=st.selectbox('Do you use online security ?',('No','Yes','No internet service'))

online_backup=st.selectbox('Do you use online backup ?',('Yes','No','No internet service'))

device_protection=st.selectbox('Do you use device protection service ?',('No','Yes','No internet service'))

tech_support=st.selectbox('Do you need tech support ?',('No','Yes','No internet service'))

streaming_tv=st.selectbox('Do you use streaming TV ?',('No','Yes','No internet service'))

streaming_movie=st.selectbox('Do you use streaming movie ?',('No','Yes','No internet service'))

contract=st.selectbox('Contract Type :',('Month-to-Month','One year','Two year'))

paperless_billing=st.selectbox('Do you use paperless billing ?',('Yes','No'))

payment_method=st.selectbox('Which payment method you use ?',('Electronic check','Mailed check','Bank transfer (automatic)', 'Credit card (automatic)'))

monthly_charg=st.slider('Monthly Charges :' ,0,120,70)

total_charg=st.slider('Total charges :',0,9000,1000)

input_df=pd.DataFrame([{
    'gender':gender,
    'SeniorCitizen':seni_citiz,
    'Partner':partner,
    'Dependents':dependent,
    'tenure':tenure,
    'PhoneService':phone_service,
    'MultipleLines':multi_line,
    'InternetService':internet_service,
    'OnlineSecurity':online_security,
    'OnlineBackup':online_backup,
    'DeviceProtection':device_protection,
    'TechSupport':tech_support,
    'StreamingTV':streaming_tv,
    'StreamingMovies':streaming_movie,
    'Contract':contract,
    'PaperlessBilling':paperless_billing,
    'PaymentMethod':payment_method,
    'MonthlyCharges':monthly_charg,
    'TotalCharges':total_charg
}])

encode_df=encode.transform(input_df)

prediction=model.predict(encode_df)

if st.button('Predict'):
    if prediction[0]=='No':
        st.success('Customer will use our service further.')
        
    else:
        st.error('Customer willnot use our service')




