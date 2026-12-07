import pandas as pd
import boto3 



df = pd.read_csv('C:\\Projeto Neobank\\transactions_train.csv')

s3_client = boto3.client('s3')
arquivo = 'C:\\Projeto Neobank\\transactions_train.csv'
bucket_name = 'neobank-datalake-alexandre'
destino = 'neobank-v2/raw/transactions_train.csv'

#carregamento = s3_client.upload_file(arquivo, bucket_name, destino)

df = df.drop_duplicates()
df = df[df['amount'] > 0]

rename = {
    'nameOrig': 'name_orig',
    'oldbalanceOrig': 'old_balance_orig',
    'newbalanceOrig': 'new_balance_orig',
    'nameDest': 'name_dest',
    'oldbalanceDest': 'old_balance_dest',
    'newbalanceDest': 'new_balance_dest',
    'isFraud': 'is_fraud'
}
df = df.rename(columns=rename)
df['is_fraud'] = df['is_fraud'].astype(bool)
print(df.dtypes)
print("Arquivo carregado com sucesso no S3!")

df.to_parquet('transactions_silver.parquet', engine='pyarrow', index=False)
destino_silver = 'neobank-v2/silver/transactions_silver.parquet'

s3_client.upload_file('transactions_silver.parquet', bucket_name, destino_silver)

print("Arquivo convertido para Parquet com sucesso!")
print("Carregando arquivo Parquet no S3...")

