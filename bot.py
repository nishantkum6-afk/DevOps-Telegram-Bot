
import os
import asyncio

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

# Load environment variables
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")


# Start Command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to Nishant DevOps Learning Bot! 🚀\n\n"
        "Learn Git, Docker, Kubernetes, Terraform and Azure."
    )


# Help Command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = """
🤖 DevOps Learning Bot - Help

Available Commands:

/start - Start the Bot
/help - Show all commands
/devops - Learn DevOps
/git - Learn Git
/docker - Learn Docker
/kubernetes - Learn Kubernetes
/terraform - Learn Terraform
/azure - Learn Azure

Happy Learning! 🚀
"""
    await update.message.reply_text(message)

async def git_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    message = """
🚀 GIT LEARNING MODULE

1. git init - Initialize repository
2. git status - Check status
3. git add . - Stage changes
4. git commit - Save changes
5. git log - View history
6. git branch - List branches
7. git checkout -b feature - Create branch
8. git pull - Download changes
9. git push - Upload commits
10. git clone URL - Clone repository

Happy Learning! 🚀
"""
    await update.message.reply_text(message)

async def docker_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    message = """
🐳 DOCKER LEARNING MODULE

1. docker --version
   Check Docker version.

2. docker pull nginx
   Download Nginx image.

3. docker images
   List available images.

4. docker ps
   Show running containers.

5. docker ps -a
   Show all containers.

6. docker run -d -p 8080:80 nginx
   Run Nginx container.

7. docker stop CONTAINER_ID
   Stop a container.

8. docker start CONTAINER_ID
   Start a stopped container.

9. docker logs CONTAINER_ID
   View container logs.

10. docker rm CONTAINER_ID
    Remove a stopped container.

Happy Learning! 🚀
"""
    await update.message.reply_text(message)

async def terraform_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    message = """
🏗️ TERRAFORM LEARNING MODULE

1. terraform --version
   Check Terraform version.

2. terraform init
   Initialize working directory.

3. terraform fmt
   Format Terraform files.

4. terraform validate
   Validate configuration.

5. terraform plan
   Preview infrastructure changes.

6. terraform apply
   Create infrastructure.

7. terraform destroy
   Destroy managed infrastructure.

8. terraform state list
   List resources in state.

9. terraform output
   Display output values.

10. terraform providers
    Show required providers.

Happy Learning! 🚀
"""
    await update.message.reply_text(message)

async def azure_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    message = """
☁️ AZURE LEARNING MODULE

1. az --version
   Check Azure CLI version.

2. az login
   Login to Azure account.

3. az account show
   Show active subscription.

4. az group list
   List resource groups.

5. az group create
   Create resource group.

6. az vm list
   List virtual machines.

7. az storage account list
   List storage accounts.

8. az resource list
   List Azure resources.

9. az logout
   Logout from Azure.

10. az account set
    Change active subscription.

Happy Learning! 🚀
"""
    await update.message.reply_text(message)

async def kubernetes_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    message = """
☸️ KUBERNETES LEARNING MODULE

1. kubectl version --client
   Check kubectl version.

2. kubectl cluster-info
   Display cluster information.

3. kubectl get nodes
   List cluster nodes.

4. kubectl get pods
   List pods.

5. kubectl get deployments
   List deployments.

6. kubectl get services
   List services.

7. kubectl describe pod POD_NAME
   Show pod details.

8. kubectl logs POD_NAME
   View pod logs.

9. kubectl apply -f deployment.yaml
   Apply Kubernetes configuration.

10. kubectl delete -f deployment.yaml
    Delete resources from configuration.

Happy Learning! 🚀
"""
    await update.message.reply_text(message)

async def devops_command(update: Update, context: ContextTypes.DEFAULT_TYPE):


    message  = """
🚀 DEVOPS LEARNING ROADMAP

1. Linux - Operating System
2. Git & GitHub - Version Control
3. Python - Scripting
4. Docker - Containerization
5. Kubernetes - Container Orchestration
6. Terraform - Infrastructure as Code
7. Azure - Cloud Computing
8. CI/CD - Automation
9. Monitoring - Prometheus & Grafana

Keep Learning, Keep Growing! 💻
"""
    await update.message.reply_text(message)



# Main Function
def main():

    if not TOKEN:
        raise ValueError("BOT_TOKEN not found in .env file")

    app = Application.builder().token(TOKEN).build()

    # Register Commands
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("git", git_command))
    app.add_handler(CommandHandler("docker", docker_command))
    app.add_handler(CommandHandler("terraform", terraform_command))
    app.add_handler(CommandHandler("azure", azure_command))
    app.add_handler(CommandHandler("kubernetes", kubernetes_command))
    app.add_handler(CommandHandler("devops", devops_command))

    print("DevOps Bot is running...")

    # Start Bot
    app.run_polling()


if __name__ == "__main__":
    main()

