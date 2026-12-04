Solar Forecast API - its backend application mainly created for [solar-forecast-frontend](https://github.com/Biotr/solar-forecast-frontend). 
This backend provides weather and solar energy forecast data using the Open-Meteo API.
Built with FastAPI, it exposes two endpoints for use.

Endpoints: <br/>
`/summary` - returns a 7-day weather overview for a given location.
Parameters:
| Name      | Type  | Range       |
| --------- | ----- | ----------- |
| latitude  | float | -90 to 90   |
| longitude | float | -180 to 180 |

Output:
| Name      | Type  |
| --------- | ----- |
| average_pressure |  int  |
| max_temperature | float |
| min_temperature |  float  |
| average_sunshine_duration | int |
| weather_status | str |

Example:
`<YOUR_IP>/summary?latitude=52.20&longitude=13.20`

Response:
```json
{
  "average_pressure": 1013,
  "max_temperature": 24.3,
  "min_temperature": 10.1,
  "average_sunshine_duration": 312,
  "weather_status": "Warm, light rainfall"
}
```
---

`/dailyforecast` - returns a 7-day forecast including min,max temperature and estimated solar energy production.
Energy is estimated as:
`energy = power × sunshine_duration (seconds) / 3600 × efficiency`

Parameters:
| Name      | Type  | Range       |
| --------- | ----- | ----------- |
| latitude  | float | -90 to 90   |
| longitude | float | -180 to 180 |
| efficiency  | float | 0 to 1   |
| power | float | 0> |

Output:
| Name      | Type  |
| --------- | ----- |
| time  | List[str] |
| weather_code | List[int] |
| min_temperature  | List[float] |
| max_temperature | List[float] |
| energy | List[float] |

Example:
`<YOUR_IP>/dailyforecast?latitude=32&longitude=12&power=2.5&efficiency=0.2`

Response:
```json
{
  "time": [
    "2025-06-22",
    "2025-06-23",
    "2025-06-24",
    "2025-06-25",
    "2025-06-26",
    "2025-06-27",
    "2025-06-28"
  ],
  "weather_code": [2, 1, 0, 0, 0, 0, 1],
  "min_temperature": [20.7, 21.6, 22.7, 24.4, 26, 24, 21.6],
  "max_temperature": [31.9, 33.5, 34.3, 36, 37.9, 35.8, 32.1],
  "energy": [6.5, 6.5, 6.5, 6.5, 6.7, 6.7, 6.7]
}
```
---

### Installation Guide

#### 1. Clone the repository
```bash
git clone https://github.com/Biotr/solar-forecast-backend.git
cd solar-forecast-backend
```

#### 2. Run locally (Python 3.14+)
```bash
cd app
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
```

#### Or run with Docker
```bash
docker build -t solar-forecast-backend ./app
docker run -p 8000:8000 solar-forecast-backend
```

The API will be available at `http://localhost:8000` (interactive docs at `http://localhost:8000/docs`).

Optional environment variables: `METEO_API_URL`, `ALLOWED_ORIGINS`, `ALLOW_CREDENTIALS`, `ALLOWED_METHODS`, `ALLOWED_HEADERS`.

#### Infrastructure Deployment (Terraform and Ansible)
Requires configured AWS credentials, Terraform, Ansible, and an SSH key pair.

1. Provision the EC2 instance with Terraform:
```bash
cd infra/terraform
terraform init
terraform apply -var="public_key_path=/path/to/your/key.pub"
```

2. Configure Docker and Nginx on the server with Ansible:
```bash
cd ../ansible
export EC2_PUBLIC_IP=$(terraform -chdir=../terraform output -raw instance_public_ip)
ansible-playbook -i inventory.yaml playbook.yaml --private-key /path/to/your/key
```

#### CI/CD 
The `Jenkinsfile` builds the Docker image, pushes it to Docker Hub, and deploys the container to the EC2 instance over SSH.

Configure the following in Jenkins before running the pipeline:
- **Credentials:**
  - `dockerhub-creds` — Username with password (Docker Hub)
  - `ec2-ssh-key` — SSH Username with private key (`ubuntu` + EC2 private key)
- **Environment variable:**
  - `EC2_PUBLIC_IP` — public IP of the provisioned EC2 instance
