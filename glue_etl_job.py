import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql import functions as F

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

BUCKET = 's3://hospital-monitoring-data-project'

# Read all 12 wards for last 1 hour only
vitals_df = (
   spark.read
        .option("basePath", f"{BUCKET}/raw/vitals/")
        .json([
            f"{BUCKET}/raw/vitals/ward=W1/year=2026/month=06/day=12/hour=03/",
            f"{BUCKET}/raw/vitals/ward=W2/year=2026/month=06/day=12/hour=03/",
            f"{BUCKET}/raw/vitals/ward=W3/year=2026/month=06/day=12/hour=03/",
            f"{BUCKET}/raw/vitals/ward=W4/year=2026/month=06/day=12/hour=03/",
            f"{BUCKET}/raw/vitals/ward=W5/year=2026/month=06/day=12/hour=03/",
            f"{BUCKET}/raw/vitals/ward=W6/year=2026/month=06/day=12/hour=03/",
            f"{BUCKET}/raw/vitals/ward=W7/year=2026/month=06/day=12/hour=03/",
            f"{BUCKET}/raw/vitals/ward=W8/year=2026/month=06/day=12/hour=03/",
            f"{BUCKET}/raw/vitals/ward=W9/year=2026/month=06/day=12/hour=03/",
            f"{BUCKET}/raw/vitals/ward=W10/year=2026/month=06/day=12/hour=03/",
            f"{BUCKET}/raw/vitals/ward=W11/year=2026/month=06/day=12/hour=03/",
            f"{BUCKET}/raw/vitals/ward=W12/year=2026/month=06/day=12/hour=03/",
        ])
).limit(10000)

# Read FHIR records
fhir_df = spark.read.json(f'{BUCKET}/fhir-batch/')

# Join vitals with patient admission info
enriched_df = vitals_df.join(
   fhir_df.select('patient_id', 'admission_date', 'diagnosis'),
   on='patient_id',
   how='left'
)

# Simple averages per patient
avg_df = vitals_df.groupBy('patient_id').agg(
   F.avg('heart_rate').alias('rolling_avg_hr'),
   F.avg('spo2').alias('rolling_avg_spo2'),
   F.avg('temperature').alias('rolling_avg_temp')
)

final_df = enriched_df.join(avg_df, on='patient_id', how='left')

# Write to curated zone
final_df.write \
   .mode('overwrite') \
   .parquet(f'{BUCKET}/curated/vitals-enriched/')

job.commit()