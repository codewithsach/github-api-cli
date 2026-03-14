# GitHub API CLI Tool

## Project Overview
This project is a secure command-line application built in Python that interacts with the GitHub REST API. It uses a GitHub Personal Access Token (PAT) for authentication and allows the user to fetch account information, list repositories, check followers, and view API rate limits.

## Features
- View authenticated user information
- List repositories with language and visibility
- View followers
- Check GitHub API rate limits
- Handle common errors such as invalid token, forbidden access, and missing resources

## Technologies Used
- Python 3
- requests library
- GitHub REST API

## Security Concepts Demonstrated
- Token-based authentication
- Secure secret handling using environment variables
- HTTPS API communication
- Error handling for authentication and authorization failures
- Rate limit awareness

## Setup Instructions

### 1. Clone or create the project folder
```bash
mkdir github-api-cli
cd github-api-cli
