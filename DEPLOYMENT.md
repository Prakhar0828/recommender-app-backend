# 🚀 Deploying to Render - Complete Guide

## 📋 Prerequisites

1. **GitHub Account** - Your code should be in a GitHub repository
2. **Render Account** - Sign up at [render.com](https://render.com)
3. **Backend Code** - Your FastAPI backend should be ready

## 🔧 Files Created for Deployment

- `render.yaml` - Render configuration file
- `start.sh` - Startup script
- `requirements.txt` - Python dependencies (updated)

## 📁 Project Structure for Render

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── database.py
│   └── routers/
├── requirements.txt
├── render.yaml
├── start.sh
└── DEPLOYMENT.md
```

## 🚀 Deployment Steps

### **Step 1: Push Code to GitHub**

```bash
# If not already done, initialize git and push to GitHub
git init
git add .
git commit -m "Prepare for Render deployment"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

### **Step 2: Deploy on Render**

1. **Go to [render.com](https://render.com)** and sign in
2. **Click "New +"** → **"Web Service"**
3. **Connect your GitHub repository**
4. **Configure the service:**

   - **Name**: `movie-recommendation-api`
   - **Environment**: `Python 3`
   - **Region**: Choose closest to you
   - **Branch**: `main`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

5. **Click "Create Web Service"**

### **Step 3: Environment Variables (Optional)**

In Render dashboard, add these environment variables:
- `ENVIRONMENT`: `production`
- `PYTHON_VERSION`: `3.11.0`

### **Step 4: Wait for Deployment**

- Render will automatically build and deploy your app
- First deployment takes 5-10 minutes
- You'll get a URL like: `https://your-app-name.onrender.com`

## 🔍 Verify Deployment

1. **Check Health Endpoint**: `https://your-app-name.onrender.com/health`
2. **Check API Docs**: `https://your-app-name.onrender.com/docs`
3. **Test Search**: `https://your-app-name.onrender.com/api/v1/movies/search?query=matrix`

## 🔗 Update Frontend

Once deployed, update your frontend API client:

```python
# In frontend/services/api_client.py
class MovieAPIClient:
    def __init__(self, base_url: str = "https://your-app-name.onrender.com/api/v1"):
        self.base_url = base_url
```

## 📊 Render Free Tier Limits

- **750 hours/month** (enough for 24/7 operation)
- **512MB RAM**
- **Sleeps after 15 minutes** of inactivity
- **First request** after sleep takes 10-30 seconds

## 🐛 Troubleshooting

### **Common Issues:**

1. **Build Fails**
   - Check `requirements.txt` has all dependencies
   - Ensure Python version compatibility

2. **App Won't Start**
   - Verify start command in render.yaml
   - Check logs in Render dashboard

3. **Database Issues**
   - SQLite works locally but consider PostgreSQL for production
   - Render provides free PostgreSQL databases

### **Check Logs:**
- Go to your service in Render dashboard
- Click "Logs" tab
- Look for error messages

## 🎯 Next Steps After Deployment

1. **Test all API endpoints**
2. **Update frontend to use production URL**
3. **Consider adding a database** (PostgreSQL on Render)
4. **Set up monitoring** and alerts

## 💡 Pro Tips

- **Use render.yaml** for infrastructure as code
- **Monitor your free tier usage**
- **Set up automatic deployments** from GitHub
- **Consider upgrading** if you need more resources

---

**Your API will be live at**: `https://your-app-name.onrender.com` 🎬✨ 