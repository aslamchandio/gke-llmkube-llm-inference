# 🚀 Deploying Kubernetes-Native LLM Inference on Google Kubernetes Engine (GKE) with LLMKube

> Run Open-Source Large Language Models (LLMs) directly on Google Kubernetes Engine (GKE) using LLMKube with an OpenAI-Compatible API.

---

<p align="center">

![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?style=for-the-badge&logo=google-cloud&logoColor=white)
![GKE](https://img.shields.io/badge/GKE-0F9D58?style=for-the-badge&logo=googlecloud&logoColor=white)
![LLM](https://img.shields.io/badge/LLM-Inference-orange?style=for-the-badge)
![OpenAI API](https://img.shields.io/badge/OpenAI-Compatible-green?style=for-the-badge)

</p>

---

# 📌 Overview

This project demonstrates how to deploy and run open-source/local LLM models inside a Kubernetes cluster using:

- ☁️ Google Kubernetes Engine (GKE)
- 🤖 LLMKube
- 🔌 OpenAI-Compatible APIs
- ⚡ GPU/CPU Inference Workloads
- 🧠 Kubernetes-Native AI Infrastructure

The setup allows Platform Engineers, DevOps Engineers, and AI teams to self-host LLM inference workloads with full control over scalability, networking, security, and observability.

---

# 🏗️ Architecture

```text
                           +----------------------+
                           |  OpenAI SDK / Curl   |
                           +----------+-----------+
                                      |
                                      v
                     +----------------------------------+
                     | OpenAI-Compatible API Endpoint   |
                     |         (LLMKube Service)        |
                     +----------------+-----------------+
                                      |
                                      v
                  +------------------------------------------+
                  |          Google Kubernetes Engine        |
                  |------------------------------------------|
                  |                                          |
                  |   +----------------------------------+   |
                  |   |       LLM Inference Pods         |   |
                  |   |                                  |   |
                  |   |  phi-4-mini / llama / mistral    |   |
                  |   +----------------------------------+   |
                  |                                          |
                  +----------------+-------------------------+
                                   |
                                   v
                      +----------------------------+
                      | GPU / CPU Node Pools       |
                      | NVIDIA T4 / L4 / A100      |
                      +----------------------------+
```

---

# ✨ Features

✅ Deploy Open-Source LLMs on Kubernetes  
✅ OpenAI-Compatible API Endpoints  
✅ GPU & CPU Support  
✅ Kubernetes-Native Scaling  
✅ Works with LangChain & LlamaIndex  
✅ Supports curl & OpenAI SDK  
✅ Ideal for Private AI Infrastructure  
✅ Production-Ready AI Inference Platform  

---

# 📋 Prerequisites

Before starting, ensure you have:

| Tool | Version |
|------|----------|
| Kubernetes | v1.27+ |
| kubectl | Latest |
| Helm | v3+ |
| Google Cloud SDK | Latest |
| Docker | Installed |
| GKE Cluster | Running |
| NVIDIA GPU Nodes | Optional |

---

# ☁️ 1️⃣ Create GKE Cluster

## 🔹 Create Standard GKE Cluster

```bash
gcloud container clusters create llm-cluster \
  --region us-central1 \
  --machine-type e2-standard-4 \
  --num-nodes 3
```

---

## 🔹 Configure kubectl Access

```bash
gcloud container clusters get-credentials llm-cluster \
  --region us-central1
```

---

## 🔹 Verify Cluster Connectivity

```bash
kubectl get nodes
```

Expected output:

```bash
NAME                                      STATUS   ROLES    AGE
gke-llm-cluster-default-pool-xxxx         Ready    <none>   5m
```

---

# 📦 2️⃣ Install LLMKube Operator

## 🔹 Add Helm Repository

```bash
helm repo add llmkube https://defilantech.github.io/LLMKube
helm repo update
```

---

## 🔹 Install LLMKube

```bash
helm install llmkube llmkube/llmkube \
  --namespace llmkube-system \
  --create-namespace
```

---

## 🔹 Verify Installation

```bash
kubectl get pods -n llmkube-system
```

Expected output:

```bash
NAME                                  READY   STATUS
llmkube-controller-xxxx               1/1     Running
```

---

# 🤖 3️⃣ Deploy an Open-Source LLM Model

## 🔹 List Available Models

```bash
llmkube catalog list
```

---

## 🔹 View Model Information

```bash
llmkube catalog info gemma-3-4b
```

---

## 🔹 Deploy Model using llmkube or manifests 

```bash
llmkube deploy  gemma-3-4b
```
```bash
kubectl apply -f 01-gemma-3-4b-model.yaml -f 02-gemma-3-4b-is.yaml
```


---

## 🔹 Verify Model Deployment

```bash
llmkube status gemma-3-4b
```

---

## 🔹 Check Kubernetes Resources

```bash
kubectl get model
kubectl describe model gemma-3-4b
```

```bash
kubectl get crds | grep llmkube
```

```bash
kubectl get pods
```

```bash
kubectl get inferenceservice
kubectl describe inferenceservice gemma-3-4b-service
```

```bash
kubectl get svc
```

Expected output:

```bash
NAME                    TYPE        CLUSTER-IP
gemma-3-4b-service      ClusterIP   10.96.x.x
```

---

# 🌐 4️⃣ Port Forward the Model API

Expose the OpenAI-Compatible API locally:

```bash
kubectl port-forward svc/phi-4-mini 8088:8080
```

Expected output:

```bash
Forwarding from 127.0.0.1:8088 -> 8080
Forwarding from [::1]:8088 -> 8080
```

---

# 🧪 5️⃣ Test the LLM API using curl

## 🔹 Chat Completion Request

```bash  
  curl -X POST http://localhost:8088/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "model": "gemma-3-4b",
        "role": "user",
        "content": "Explain Kubernetes in one sentence"
      }
    ],
    "max_tokens": 80
  }'
```

---

## 🔹 Example Response

```json
{
  "choices": [
    {
      "message": {
        "content": "Kubernetes is a container orchestration platform for automating deployment, scaling, and management of applications."
      }
    }
  ]
}
```

---

# 🐍 6️⃣ Test using OpenAI Python SDK

## 🔹 Install OpenAI SDK

```bash
pip install openai
```

---

## 🔹 Python Example

```python
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:8088/v1",
    api_key="not-needed"
)

response = client.chat.completions.create(
    model="phi-4-mini",
    messages=[
        {
            "role": "user",
            "content": "What is Kubernetes?"
        }
    ],
)

print(response.choices[0].message.content)
```

---

# ⚡ 7️⃣ Deploy GPU-Based Models

## 🔹 Create GPU Node Pool

```bash
gcloud container node-pools create gpu-pool \
  --cluster llm-cluster \
  --region us-central1 \
  --machine-type g2-standard-4 \
  --accelerator type=nvidia-tesla-t4,count=1 \
  --num-nodes 1
```

---

## 🔹 Deploy GPU Model

```bash
llmkube deploy llama-3.1-8b \
  --gpu \
  --gpu-count 1
```

---

# 📊 8️⃣ Useful Kubernetes Commands

## 🔹 View Pods

```bash
kubectl get pods -A
```

---

## 🔹 View Logs

```bash
kubectl logs <pod-name>
```

---

## 🔹 Describe Pod

```bash
kubectl describe pod <pod-name>
```

---

## 🔹 Monitor Resource Usage

```bash
kubectl top pods
```

---

# 🔐 9️⃣ Production Best Practices

## Recommended Enhancements

### Kubernetes Security

- Private GKE Clusters
- Workload Identity
- RBAC Policies
- Network Policies

### AI Infrastructure

- GPU Autoscaling
- HPA / Cluster Autoscaler
- Dedicated GPU Node Pools
- Model Caching

### Observability

- Prometheus
- Grafana
- Cloud Monitoring
- Loki Logging

### Networking

- HTTPS Load Balancer
- Cloud Armor WAF
- Internal Load Balancers
- Service Mesh (Istio)

---

# 🧠 1️⃣0️⃣ Key Learning

Kubernetes is evolving beyond microservices into a powerful AI infrastructure platform.

By combining:

- ☁️ GKE
- 🤖 LLMKube
- ⚡ OpenAI-Compatible APIs
- 🧠 Open-Source LLMs

teams can build scalable, secure, and production-ready AI inference platforms directly inside Kubernetes.

---

# 📚 References

| Resource | Link |
|----------|------|
| LLMKube GitHub | https://github.com/defilantech/llmkube |
| LLMKube Docs | https://llmkube.com/docs/getting-started |
| Google Kubernetes Engine | https://cloud.google.com/kubernetes-engine |

---

# 🏷️ Tags

```text
Kubernetes • GKE • LLM • AI • MLOps • DevOps
Platform Engineering • OpenAI API • Cloud Native
Google Cloud • AI Infrastructure • GPU Computing
```

---

# 👨‍💻 Author

## Aslam Chandio

Cloud & DevOps Engineer

### Skills

- Kubernetes (GKE / EKS)
- Terraform
- GitOps
- CI/CD
- AI Infrastructure
- Platform Engineering
- Cloud Networking
- Multi-Cloud Architecture

---

# ⭐ Support

If you found this project useful:

⭐ Star the repository  
🍴 Fork the project  
📢 Share with the community

---
