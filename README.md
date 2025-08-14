To deploy:

```bash
docker compose up
```
This will deploy Minio (with auto-creation of buckets - see MINIO_BUCKETS in the docker compose) and Spark (Spark master and spark-worker)


To run import:
```bash
source activate.sh
spark-submit --packages io.delta:delta-spark_2.13:4.0.0,org.apache.spark:spark-hadoop-cloud_2.13:4.0.0 /home/pedroq/workspace/deltalake_test/src/deltalake_test/test.py
```