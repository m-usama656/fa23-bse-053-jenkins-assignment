# Assignment Submission Portal – Jenkins CI (FA23-BSE-053)

Flask portal that accepts name, registration number, assignment title and submission URL, validates them and saves valid submissions.

## Run locally
    pip install -r requirements.txt
    python app.py          # http://localhost:5000
    pytest                 # run tests
    python report_receiver.py   # local report receiver on port 5001 (run outside Docker)

## Jenkins setup (Docker)
    docker network create fa23-bse-053-jenkins-network
    docker volume create fa23-bse-053-jenkins-home
    docker volume create fa23-bse-053-agent-workspace
    docker run -d --name fa23-bse-053-jenkins-controller --network fa23-bse-053-jenkins-network --cpus 2 --memory 2g -p 8080:8080 -v fa23-bse-053-jenkins-home:/var/jenkins_home jenkins/jenkins:lts-jdk17
    docker build -t fa23-bse-053-agent -f Dockerfile.agent .
    docker run -d --name fa23-bse-053-jenkins-agent --network fa23-bse-053-jenkins-network --cpus 1 --memory 1g --add-host=host.docker.internal:host-gateway -v fa23-bse-053-agent-workspace:/home/jenkins/agent -e JENKINS_URL=http://fa23-bse-053-jenkins-controller:8080 -e JENKINS_AGENT_NAME=fa23-bse-053-linux -e JENKINS_SECRET=<SECRET> -e JENKINS_WEB_SOCKET=true -e JENKINS_AGENT_WORKDIR=/home/jenkins/agent fa23-bse-053-agent

In Jenkins: set Built-In Node executors to 0, create node `fa23-bse-053-linux` (label `fa23-bse-053-linux`, 1 executor, remote root `/home/jenkins/agent`, WebSocket), then create Pipeline job `fa23-bse-053-assignment-pipeline` from SCM (this repo) with Poll SCM `H/2 * * * *`.

## Pipeline
Checkout → Environment Check → Install Dependencies → Test → Generate Report → Archive Artifacts → Send Report (to http://host.docker.internal:5001/report).
