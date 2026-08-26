# Docker & Kubernetes Labs

Two small, self-contained labs demonstrating containerization workflows.

## 1. pyspark-etl
A minimal PySpark ETL job containerized with Docker and deployed to Kubernetes
(via minikube) using Spark's native Kubernetes scheduler (`spark-submit --master k8s://...`).

## 2. jupyter-lab-image
A custom Jupyter Notebook image (pandas, matplotlib, scikit-learn) built with
Docker and pushed to Docker Hub.

See each subfolder for its own Dockerfile and source files.
