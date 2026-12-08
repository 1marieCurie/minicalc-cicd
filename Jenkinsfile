pipeline {

    agent any

    options {
        skipDefaultCheckout()
        disableConcurrentBuilds()
        timestamps()
    }

    environment {
        DOCKER_IMAGE = '1mariecurie/minicalc:1.0'
        CONTAINER_NAME = 'minicalc-app'
        APP_PORT = '5001'
    }

    stages {

        stage('1 - Checkout') {
            steps {
                checkout scm
            }
        }

        stage('2 - Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        stage('3 - Unit Tests') {
            steps {
                sh '''
                    .venv/bin/python -m pytest -v --junitxml=results.xml
                '''
            }

            post {
                always {
                    junit 'results.xml'
                }
            }
        }

        stage('4 - Build Docker Image') {
            steps {
                sh '''
                    docker build -t "$DOCKER_IMAGE" .
                '''
            }
        }

        stage('5 - Push to Docker Hub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_TOKEN'
                    )
                ]) {
                    sh '''
                        set +x

                        export DOCKER_CONFIG=$(mktemp -d)
                        trap 'rm -rf "$DOCKER_CONFIG"' EXIT

                        printf '%s' "$DOCKER_TOKEN" | docker login \
                            -u "$DOCKER_USER" --password-stdin

                        docker push "$DOCKER_IMAGE"

                        docker logout
                    '''
                }
            }
        }

        stage('6 - Pull from Docker Hub') {
            steps {
                sh '''
                    docker pull "$DOCKER_IMAGE"
                '''
            }
        }

        stage('7 - Deploy Application') {
            steps {
                sh '''
                    if docker container inspect "$CONTAINER_NAME" > /dev/null 2>&1; then
                        docker rm -f "$CONTAINER_NAME"
                    fi

                    docker run -d \
                        --name "$CONTAINER_NAME" \
                        -p "127.0.0.1:$APP_PORT:5000" \
                        "$DOCKER_IMAGE"

                    docker ps --filter "name=$CONTAINER_NAME"
                '''
            }
        }

        stage('8 - Verify Deployment') {
            steps {
                sh '''
                    for i in $(seq 1 15); do

                        if docker exec "$CONTAINER_NAME" python -c \
                            'import urllib.request, json; data = json.load(urllib.request.urlopen("http://127.0.0.1:5000/health", timeout=3)); assert data["status"] == "ok"; print(data)'
                        then
                            echo "Deployment verified successfully!"
                            exit 0
                        fi

                        sleep 3
                    done

                    echo "Deployment verification failed!"
                    docker logs "$CONTAINER_NAME"
                    exit 1
                '''
            }
        }
    }

    post {
        success {
            echo 'CI/CD pipeline completed successfully!'
            echo 'MiniCalc: http://localhost:5001'
        }

        failure {
            echo 'Pipeline failed. Check the console logs.'
        }

        always {
            echo 'Pipeline execution finished.'
        }
    }
}