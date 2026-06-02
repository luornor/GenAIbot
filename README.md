# Simple GenAI Bot with Amazon EC2 and Amazon Bedrock

A beginner-friendly cloud project that demonstrates how a simple Generative AI web application works using **Amazon EC2**, **Apache HTTP Server**, **Python CGI**, **Boto3**, **IAM roles**, and **Amazon Bedrock**.

The application provides a basic web page where a user enters a prompt, submits it, and receives a generated response from a large language model through Amazon Bedrock.

---

## Project Screenshot

> Replace the placeholder below with a screenshot of your completed web interface.

![Project Homepage Screenshot](images/homepage-screenshot.png)

> Replace the placeholder below with a screenshot showing the generated AI response.

![AI Response Screenshot](images/response-screenshot.png)

> Replace the placeholder below with a screenshot of your EC2 instance running in the AWS Console.

![EC2 Instance Screenshot](images/ec2-instance-screenshot.png)

> Replace the placeholder below with a screenshot of your IAM role attached to the EC2 instance.

![IAM Role Screenshot](images/iam-role-screenshot.png)

---

## Project Overview

This project is a simple one-shot Generative AI bot hosted on an Amazon EC2 instance. The user enters text into a browser-based form, and the backend Python script sends the prompt to Amazon Bedrock using the AWS SDK for Python, Boto3.

The EC2 instance assumes an IAM role with permission to access Amazon Bedrock. This avoids storing AWS access keys directly in the application code and follows a better cloud security practice.

---

## Architecture

```text
User Browser
    |
    | HTTP Request
    v
Amazon EC2 Instance
    |
    | Apache Web Server
    v
Python CGI Script
    |
    | Boto3 Bedrock Runtime API Call
    v
Amazon Bedrock
    |
    | LLM Response
    v
Web Browser Output
```

---

## Architecture Diagram Placeholder

> Add your own architecture diagram here. You can create one using diagrams.net, Canva, PowerPoint, or draw.io.

![Architecture Diagram](images/architecture-diagram.png)

---

## Technologies Used

- Amazon Web Services, AWS
- Amazon EC2
- Amazon Bedrock
- IAM Roles
- Security Groups
- Apache HTTP Server
- Python 3
- Boto3
- HTML
- CSS
- CGI scripting
- Linux command line

---

## Key Features

- Browser-based text input form
- Python backend script for processing user prompts
- Integration with Amazon Bedrock using Boto3
- IAM role-based permissions for secure AWS access
- Hosted on an Amazon Linux 2023 EC2 instance
- Simple and customizable user interface
- Beginner-friendly cloud deployment workflow

---

## What I Built

I built a simple Generative AI web application that allows users to submit a text prompt through a web page and receive an AI-generated response. The application runs on an Amazon EC2 instance using Apache as the web server. A Python CGI script receives the form input, sends the prompt to Amazon Bedrock through Boto3, and displays the generated response back to the user in the browser.

This project helped me understand how cloud-hosted AI applications connect frontend interfaces, backend scripts, cloud permissions, and managed AI services.

---

## How It Works

1. A user opens the public IPv4 address of the EC2 instance in a browser.
2. The browser loads the HTML page hosted by Apache.
3. The user enters a prompt and submits the form.
4. The form sends the prompt to a Python CGI script.
5. The Python script uses Boto3 to call Amazon Bedrock.
6. Amazon Bedrock processes the prompt using a foundation model.
7. The response is returned to the Python script.
8. The generated text is displayed on the web page.

---

## Setup Summary

### 1. Launch EC2 Instance

An Amazon Linux 2023 EC2 instance was launched using a `t3.micro` instance type.

### 2. Configure Security Group

The security group was configured to allow:

- SSH traffic for EC2 Instance Connect
- HTTP traffic on port 80 for browser access

### 3. Create IAM Role

An IAM role was created for EC2 and attached to the instance. The role included permissions for Amazon Bedrock access.

### 4. Install Required Software

The following software was installed on the EC2 instance:

```bash
sudo yum update -y
sudo yum install -y httpd
sudo systemctl start httpd
sudo systemctl enable httpd
sudo yum install -y python3 python3-pip
sudo pip3 install boto3
```

### 5. Deploy Web Files

The HTML file was placed in:

```text
/var/www/html/index.html
```

The Python CGI script was placed in:

```text
/var/www/cgi-bin/process_text.py
```

The script was made executable using:

```bash
sudo chmod +x /var/www/cgi-bin/process_text.py
sudo chmod 755 /var/www/cgi-bin
sudo systemctl restart httpd
```

---

## Main Files

```text
project-root/
│
├── index.html
├── process_text.py
├── README.md
└── images/
    ├── homepage-screenshot.png
    ├── response-screenshot.png
    ├── ec2-instance-screenshot.png
    ├── iam-role-screenshot.png
    └── architecture-diagram.png
```

---

## Example Prompt

```text
Explain IP address classes in simple terms.
```

## Example Output Placeholder

> Add a screenshot or copied result from your app here.

```text
The AI response will appear here.
```

---

## Security Notes

This project was created for learning and demonstration purposes. Some settings used in the project are simple but should be improved for production use.

Recommended improvements include:

- Restricting SSH access instead of allowing it from anywhere
- Using HTTPS instead of HTTP
- Applying least-privilege IAM permissions instead of broad access
- Adding input validation and better error handling
- Moving from CGI to a modern backend framework such as Flask or FastAPI
- Using a custom domain name and SSL certificate

---

## Cost Notes

Running this project may consume AWS credits. EC2 compute time, EBS storage, and Amazon Bedrock model invocations can create charges.

To reduce costs:

- Stop the EC2 instance when not using it
- Terminate the instance after completing the project
- Delete unused storage volumes if they are not needed
- Monitor AWS Billing and Credits regularly
- Avoid making unnecessary Bedrock API calls

---

## Challenges Faced

Some challenges encountered during the project included:

- Configuring the EC2 security group correctly for browser access
- Ensuring Apache was running properly
- Placing files in the correct Apache directories
- Making the Python CGI script executable
- Understanding how IAM roles allow EC2 to call Amazon Bedrock
- Improving the user interface from a plain default HTML page

---

## Lessons Learned

Through this project, I learned how to:

- Launch and connect to an EC2 instance
- Configure a security group for web access
- Install and manage Apache on Amazon Linux
- Use IAM roles to give AWS services permissions securely
- Use Python and Boto3 to call Amazon Bedrock
- Deploy a simple web application on a cloud server
- Understand the basic architecture of a Generative AI application

---

## Possible Future Improvements

Future improvements could include:

- Adding a better frontend design
- Displaying Markdown-formatted responses properly
- Adding loading indicators while the AI is generating a response
- Creating a chat-style interface
- Storing previous prompts and responses
- Adding user authentication
- Deploying the app with Flask or FastAPI
- Using Amazon Bedrock Knowledge Bases
- Adding a custom domain and HTTPS
- Creating an automated deployment script

---

## CV / Resume Project Description

**Generative AI Web Bot on AWS**

Built and deployed a simple Generative AI web application using Amazon EC2, Apache, Python CGI, Boto3, IAM roles, and Amazon Bedrock. Configured EC2 networking and security groups, attached IAM permissions for Bedrock access, and integrated a foundation model through the Bedrock Runtime API to process user prompts from a browser-based interface.

**Skills Demonstrated:** AWS EC2, IAM, Security Groups, Apache, Python, Boto3, Amazon Bedrock, Generative AI, Cloud Deployment, Linux

---

## Author

**Name:** [Your Name]  
**Role:** [Your Role or Career Goal]  
**LinkedIn:** [Your LinkedIn Profile Link]  
**GitHub:** [Your GitHub Profile Link]  
**Project Date:** [Month Year]

---

## Repository Notes

Before uploading this project to GitHub:

1. Add your screenshots to the `images/` folder.
2. Rename this file to `README.md` if needed.
3. Do not upload AWS credentials or private keys.
4. Add a short project description to your GitHub repository.
5. Include the project link on your CV or portfolio.

# GenAIbot
