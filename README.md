# Docker & Kubernetes Labs

Two small, self-contained labs that walk through containerizing a workload, publishing it to Docker Hub and running it on Kubernetes.

| Lab | What it shows |
|---|---|
| [`pyspark-etl`](pyspark-etl/) | A PySpark ETL job packaged on `apache/spark-py`, run locally with Docker and on Kubernetes (minikube) through Spark's native scheduler |
| [`jupyter-lab-image`](jupyter-lab-image/) | A custom Jupyter image with pandas, matplotlib and scikit-learn, pushed to Docker Hub |

Both images are built and pushed automatically by GitHub Actions on every push to `main`. Pull requests only build them.

---

## 1. pyspark-etl

`etl_job.py` reads `data/input.csv` (`category,amount`), drops non-positive amounts, and counts records per category:

```
+-----------+-----------+
|category   |num_records|
+-----------+-----------+
|groceries  |2          |
|electronics|1          |
+-----------+-----------+
```

The input path can be overridden with the `INPUT_PATH` environment variable.

**Run with Docker**

```bash
cd pyspark-etl
docker build -t pyspark-etl:lab .
docker run --rm pyspark-etl:lab \
  /opt/spark/bin/spark-submit /opt/spark/work-dir/etl_job.py
```

**Run on Kubernetes (minikube)**

```bash
minikube start --cpus 4 --memory 6g
minikube image load pyspark-etl:lab

kubectl create serviceaccount spark
kubectl create clusterrolebinding spark-role \
  --clusterrole=edit --serviceaccount=default:spark

spark-submit \
  --master k8s://$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}') \
  --deploy-mode cluster \
  --name simple-etl \
  --conf spark.kubernetes.container.image=pyspark-etl:lab \
  --conf spark.kubernetes.container.image.pullPolicy=Never \
  --conf spark.kubernetes.authenticate.driver.serviceAccountName=spark \
  local:///opt/spark/work-dir/etl_job.py

kubectl logs -l spark-role=driver --tail 20
```

## 2. jupyter-lab-image

```bash
cd jupyter-lab-image
docker build -t my-jupyter-lab .
docker run --rm -p 8888:8888 my-jupyter-lab
```

Open the `http://127.0.0.1:8888/?token=…` URL printed in the logs.

To publish it yourself:

```bash
docker tag my-jupyter-lab <dockerhub-user>/my-jupyter-lab:latest
docker push <dockerhub-user>/my-jupyter-lab:latest
```

## CI/CD

`.github/workflows/docker-build-push.yml` builds both images. On `main` it logs in with the `DOCKERHUB_USERNAME` / `DOCKERHUB_TOKEN` repository secrets and pushes:

- `<user>/my-jupyter-lab:latest`
- `<user>/pyspark-etl:lab`
