<div align="center">

<img src="https://capsule-render.vercel.app/api?type=slice&height=230&color=0:0f2027,50:203a43,100:2c5364&text=Deepak%20Gouda&fontSize=56&fontColor=FFFFFF&fontAlignY=42&desc=AWS%20Cloud%20%C2%B7%20DevOps%20%C2%B7%20Infrastructure%20as%20Code&descSize=18&descColor=FF9900&descAlignY=62" width="100%" alt="Deepak Gouda - AWS Cloud and DevOps"/>

<a href="https://www.linkedin.com/in/deepak-gouda-38805731a/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
<a href="mailto:deepakgouda900@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-EA4335?style=flat-square&logo=gmail&logoColor=white" alt="Email"/></a>
<a href="https://github.com/Deepak09-design?tab=followers"><img src="https://img.shields.io/github/followers/Deepak09-design?style=flat-square&logo=github&label=Followers" alt="Followers"/></a>
<img src="https://img.shields.io/badge/Status-Open%20to%20work-2ea44f?style=flat-square" alt="Open to work"/>
<img src="https://komarev.com/ghpvc/?username=Deepak09-design&style=flat-square&color=203a43&label=Views" alt="Profile views"/>

</div>

```bash
deepak@cloud:~$ whoami
Deepak Gouda, aspiring AWS Cloud & DevOps Engineer

deepak@cloud:~$ cat what-i-do.txt
Build on AWS  ->  provision with Terraform  ->  ship with CI/CD  ->  monitor with Prometheus & Grafana

deepak@cloud:~$ cat status.txt
Looking for an entry-level Cloud / DevOps role. Learning in public. Shipping every week.
```

---

## 🧭 At a Glance

| 🎯 Target role | 🛠️ Core skills | 📦 Shipped | 📚 Now learning |
|---|---|---|---|
| Cloud / DevOps Engineer (entry level) | AWS · Terraform · CI/CD · Monitoring | Serverless store + monitoring stack | Kubernetes · OpenTofu |

---

## 🚀 Projects

### 🛒 Nova Store: Serverless E-Commerce on AWS

A full-stack store with authentication, products, cart and orders. Everything runs on managed AWS services; infrastructure is Terraform and the frontend deploys through GitHub Actions.

```mermaid
sequenceDiagram
    actor U as User
    participant CF as CloudFront
    participant S3 as S3 (frontend)
    participant AG as API Gateway
    participant CG as Cognito
    participant L as Lambda
    participant DB as DynamoDB
    U->>CF: Open site
    CF->>S3: Fetch static files
    U->>AG: API request + token
    AG->>CG: Validate user
    AG->>L: Invoke function
    L->>DB: Read / write data
    L-->>U: JSON response
```

<details>
<summary><b>Stack and what I automated</b></summary>

- **Compute and API:** Lambda, API Gateway
- **Auth and data:** Cognito, DynamoDB
- **Delivery:** S3 static hosting behind CloudFront
- **IaC:** Terraform for the AWS resources
- **CI/CD:** GitHub Actions deploys the frontend on push

</details>

<a href="https://github.com/Deepak09-design/nova-store-serverless-ecommerce"><img src="https://img.shields.io/badge/Source-181717?style=for-the-badge&logo=github&logoColor=white" alt="Source"/></a>
<a href="https://dgl7ebvdwpyj2.cloudfront.net"><img src="https://img.shields.io/website?url=https%3A%2F%2Fdgl7ebvdwpyj2.cloudfront.net&up_message=Live%20Demo&down_message=Site%20Down&label=&style=for-the-badge&logo=amazonaws&logoColor=white" alt="Live demo status"/></a>

<!--START_SECTION:status-->
**Nova Store:** 🔴 Unreachable · checked 09 Dec 2026, 11:26 UTC
<!--END_SECTION:status-->

---

### 📊 AWS Monitoring & Alerting Stack

Two EC2 instances: one is monitored, the other runs the monitoring tools. Metrics become dashboards, and alert rules notify me on Slack.

```mermaid
flowchart TB
    subgraph AWS[AWS Cloud]
        T[EC2 Target Server]
        subgraph M[EC2 Monitoring Server]
            P[Prometheus]
            G[Grafana]
            A[Alertmanager]
        end
    end
    T -- metrics --> P
    P --> G
    P -- alert rules --> A
    A --> S[Slack]
```

<a href="https://github.com/Deepak09-design/aws-prometheus-grafana-monitoring"><img src="https://img.shields.io/badge/Source-181717?style=for-the-badge&logo=github&logoColor=white" alt="Source"/></a>

---

## 🔬 Learning in Public

I practise Terraform in small daily steps and I'm extending it into **OpenTofu** deployments of AWS EC2. The newest work shows up in the repository list below as soon as I push it.

- [x] AWS core services and networking
- [x] Terraform infrastructure as code
- [x] Jenkins pipelines
- [x] Monitoring with Prometheus, Grafana and Alertmanager
- [ ] Kubernetes: deployments, services, scaling
- [ ] Advanced GitHub Actions pipelines
- [ ] Terraform to OpenTofu migration

---

## 🧰 Skills

| Level | Technologies |
|---|---|
| **Hands-on (built projects)** | AWS (EC2, VPC, IAM, S3, Lambda, API Gateway, DynamoDB, Cognito, CloudFront) · Terraform · GitHub Actions · Jenkins · Prometheus · Grafana · Linux · Git |
| **Familiar** | Docker · Ansible · Python · Bash |
| **Learning now** | Kubernetes · OpenTofu |

<div align="center">

<img src="https://skillicons.dev/icons?i=aws,terraform,githubactions,jenkins,docker,kubernetes,ansible,prometheus,grafana,linux,python,bash,git&theme=dark" alt="Tech stack"/>

</div>

---

## 🗂️ Latest Repositories

<!--START_SECTION:repos-->
| Repository | About | Language | ⭐ | Last push |
|---|---|---|---|---|
| [terraform-practice](https://github.com/Deepak09-design/terraform-practice) |  | HCL | 0 | 2026-12-09 |
| [deepak-portfolio](https://github.com/Deepak09-design/deepak-portfolio) | AWS Cloud & DevOps Engineer Portfolio | CSS | 0 | 2026-12-08 |
| [aws-prometheus-grafana-monitoring](https://github.com/Deepak09-design/aws-prometheus-grafana-monitoring) | AWS EC2 Monitoring using Prometheus, Grafana and Slack | - | 0 | 2026-12-07 |
| [GEN-AI](https://github.com/Deepak09-design/GEN-AI) |  | - | 0 | 2026-12-06 |
| [nova-store-serverless-ecommerce](https://github.com/Deepak09-design/nova-store-serverless-ecommerce) | Full-stack serverless e-commerce application using AWS, React, Lambda, DynamoDB, Aurora, OpenSearch, Docker and DevOps automation. | JavaScript | 0 | 2026-11-29 |
| [github-actions-ecr-cicd](https://github.com/Deepak09-design/github-actions-ecr-cicd) |  | Python | 0 | 2026-11-17 |
<!--END_SECTION:repos-->

## ⚡ Recent Activity

<!--START_SECTION:activity-->
<!--END_SECTION:activity-->

---

## 📈 GitHub Stats

<div align="center">

<img height="165" src="https://github-readme-stats.vercel.app/api?username=Deepak09-design&show_icons=true&theme=radical&hide_border=true&rank_icon=github" alt="GitHub stats"/>
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Deepak09-design&layout=compact&theme=radical&hide_border=true" alt="Top languages"/>

<img width="70%" src="https://streak-stats.demolab.com?user=Deepak09-design&theme=radical&hide_border=true" alt="Contribution streak"/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Deepak09-design/Deepak09-design/output/github-snake-dark.svg"/>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Deepak09-design/Deepak09-design/output/github-snake.svg"/>
  <img alt="Contribution snake" src="https://raw.githubusercontent.com/Deepak09-design/Deepak09-design/output/github-snake-dark.svg"/>
</picture>

</div>

---

<div align="center">

### 🤝 Let's build something

<a href="https://www.linkedin.com/in/deepak-gouda-38805731a/"><img src="https://img.shields.io/badge/LinkedIn-Deepak%20Gouda-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
<a href="mailto:deepakgouda900@gmail.com"><img src="https://img.shields.io/badge/Email-deepakgouda900@gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>

<!--START_SECTION:updated-->
<sub>Last auto-updated: 09 Dec 2026, 11:26 UTC</sub>
<!--END_SECTION:updated-->

<img src="https://capsule-render.vercel.app/api?type=waving&height=90&color=0:2c5364,50:203a43,100:0f2027&section=footer" width="100%" alt="Footer"/>

</div>