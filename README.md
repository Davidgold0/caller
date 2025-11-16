# URL Caller App

A simple Python application that calls a URL specified in an environment variable.

## Local Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure the URL:**
   - Copy `.env.example` to `.env` (already done)
   - Edit `.env` and set your desired URL:
     ```
     API_URL=https://your-api-endpoint.com
     ```

3. **Run the application:**
   ```bash
   python app.py
   ```

## Railway Deployment

### Quick Deploy

1. **Push to GitHub** (if not already done):
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-repo-url>
   git push -u origin main
   ```

2. **Deploy on Railway:**
   - Go to [Railway](https://railway.app)
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Select your repository
   - Railway will automatically detect the Python app

3. **Set Environment Variable:**
   - In your Railway project, go to "Variables"
   - Add variable: `API_URL` with your desired URL
   - Example: `https://api.github.com/zen`

4. **Deploy:**
   - Railway will automatically deploy your app
   - The app will run once and call the specified URL

### Files for Railway

- `Procfile` - Tells Railway how to run the app
- `runtime.txt` - Specifies Python version
- `requirements.txt` - Python dependencies

## How It Works

The app will:
- Read the `API_URL` from environment variables
- Make an HTTP GET request to that URL
- Display the status code, headers, and response body

## Example Output

With the default configuration (GitHub's Zen API):
```
Calling URL: https://api.github.com/zen

Status Code: 200
Response Headers: {...}

Response Body:
Design for failure.
```

## Configuration

The app uses the following environment variables:
- `API_URL` - The URL to call (required)
- `USE_POST` - Set to `true` for POST request, `false` for GET (default: `false`)

**Local development:** Set in `.env` file  
**Railway deployment:** Set in Railway dashboard under "Variables"
