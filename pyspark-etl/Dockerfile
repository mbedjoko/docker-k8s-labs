FROM apache/spark-py:v3.4.0

USER root
WORKDIR /opt/spark/work-dir

COPY etl_job.py /opt/spark/work-dir/etl_job.py
COPY data/ /opt/spark/data/
RUN chmod -R 777 /opt/spark/data

USER 185
