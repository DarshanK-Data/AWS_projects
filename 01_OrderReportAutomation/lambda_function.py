import json
import boto3 
import pandas as pd
from io import StringIO
from datetime import datetime

s3 = boto3.client('s3')

def lambda_handler(event, context):
    try :
        bucket_name = event['Records'][0]['s3']['bucket']['name']
        input_key = event['Records'][0]['s3']['object']['key']
        responce = s3.get_object(Bucket = bucket_name ,Key = input_key)
        csv_content = responce['Body'].read().decode('utf-8')
        df = pd.read_csv(StringIO(csv_content))
        
        df['revenue'] = df['quantity'] * df['price']
        result_df = df.groupby('city').agg(
            total_revenue = ('revenue','sum')
        )
        result_df = result_df.sort_values(by ='total_revenue',ascending=False)
        output_buffer = StringIO()
        result_df.to_csv(output_buffer, index=False)
            
        date_str = datetime.now().strftime("%Y-%m-%d")
        file_name = 'city_revenue_summary'
        output_key = f"reports/{file_name}_{date_str}.csv"
        
        s3.put_object(
                Bucket=bucket_name,
                Key=output_key,
                Body=output_buffer.getvalue())   
        

        return {
                "statusCode": 200,
                "message": f"File processed and saved to {output_key}"
            }
    except Exception as e:
            return {
                "statusCode": 500,
                "error": str(e)
            }