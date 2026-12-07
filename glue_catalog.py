import boto3

glue = boto3.client('glue')

try:
    response = glue.create_database(
        DatabaseInput={
            'Name': 'neobank_v2_db',

        }
    )
except: 
    print("Banco de dados já existe.")



try:
    glue.create_crawler(
    Name='neobank_v2_crawler_silver',
    Role='arn:aws:iam::149536498572:role/Silver_role',
    DatabaseName='neobank_v2_db',
    Targets=
            {'S3Targets':[{'Path': 's3://neobank-datalake-alexandre/neobank-v2/silver/'}]}
    )
except glue.exceptions.AlreadyExistsException: 
    print("Crawler já existe.")


glue.start_crawler(Name='neobank_v2_crawler_silver')
print("Crawler iniciado com sucesso!")


