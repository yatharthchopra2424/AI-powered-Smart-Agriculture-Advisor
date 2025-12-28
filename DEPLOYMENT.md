# 🚀 DEPLOYMENT CHECKLIST

## ✅ Pre-Launch Checklist

### 📋 Before You Start
- [ ] Python 3.8+ installed
- [ ] pip package manager available
- [ ] `cleaned_data.csv` prepared
- [ ] All project files in place

### 🔧 Setup Phase
- [ ] Run `pip install -r requirements.txt`
- [ ] Verify all packages installed (`python test_setup.py`)
- [ ] Place `cleaned_data.csv` in root directory
- [ ] Check CSV has all required columns

### 🤖 Model Training
- [ ] Run `python train_model.py`
- [ ] Wait for training to complete (~2 minutes)
- [ ] Verify model files created in `models_saved/`:
  - [ ] `crop_yield_model.pkl`
  - [ ] `crop_season_encoder.pkl`
  - [ ] `target_encodings.pkl`
- [ ] Check `feature_importance.csv` generated
- [ ] Review model metrics (R² should be > 0.90)

### 🎨 Frontend Verification
- [ ] Run `streamlit run app.py`
- [ ] App opens in browser
- [ ] All 4 pages load correctly:
  - [ ] Home page with hero section
  - [ ] Predict page with forms
  - [ ] Analytics page with charts
  - [ ] About page with information
- [ ] Navigation works (navbar + sidebar)
- [ ] CSS loads correctly (dark theme)
- [ ] No console errors

### 🧪 Functionality Testing
- [ ] Make a test prediction
  - [ ] Select state and district
  - [ ] Choose crop and season
  - [ ] Enter area and production
  - [ ] Click "Predict Yield"
  - [ ] Results display correctly
- [ ] View analytics charts
- [ ] All visualizations render
- [ ] No error messages

## 🌐 Local Deployment

### Running Locally
```bash
# Option 1: Direct command
streamlit run app.py

# Option 2: Use launcher
# Windows: run.bat
# Linux/Mac: ./run.sh

# Option 3: Custom port
streamlit run app.py --server.port 8502
```

### Access Points
- Local: `http://localhost:8501`
- Network: `http://YOUR_IP:8501`

### For Network Access
```bash
streamlit run app.py --server.address 0.0.0.0
```

## ☁️ Cloud Deployment Options

### Option 1: Streamlit Cloud (FREE)
**Pros:** Free, Easy, Integrated with GitHub
**Steps:**
1. Push code to GitHub
2. Go to share.streamlit.io
3. Connect repository
4. Deploy!

**Preparation:**
- [ ] Create GitHub repository
- [ ] Push all code to GitHub
- [ ] Add `cleaned_data.csv` to `.gitignore` if sensitive
- [ ] Ensure `requirements.txt` is up to date
- [ ] Add `.streamlit/config.toml` for theme

**Note:** Upload CSV through Streamlit Cloud interface or use cloud storage

### Option 2: Heroku
**Pros:** Scalable, Custom domain support
**Steps:**
1. Create `Procfile`:
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

2. Create `setup.sh`:
```bash
mkdir -p ~/.streamlit/
echo "[server]
headless = true
port = $PORT
enableCORS = false
" > ~/.streamlit/config.toml
```

3. Deploy:
```bash
heroku create your-app-name
git push heroku main
```

**Preparation:**
- [ ] Install Heroku CLI
- [ ] Create Heroku account
- [ ] Create `Procfile`
- [ ] Create `setup.sh`
- [ ] Update `requirements.txt`

### Option 3: AWS EC2
**Pros:** Full control, Scalable
**Steps:**
1. Launch EC2 instance (Ubuntu)
2. SSH into instance
3. Install Python and dependencies
4. Clone repository
5. Run with screen/tmux

**Commands:**
```bash
# Install dependencies
sudo apt update
sudo apt install python3-pip
pip3 install -r requirements.txt

# Run in background
screen -S agripredict
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
# Press Ctrl+A+D to detach
```

**Preparation:**
- [ ] AWS account created
- [ ] EC2 instance launched
- [ ] Security group configured (port 8501)
- [ ] Elastic IP assigned

### Option 4: Docker Container
**Pros:** Portable, Consistent environment

**Create `Dockerfile`:**
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

**Build and Run:**
```bash
docker build -t agripredict .
docker run -p 8501:8501 agripredict
```

**Preparation:**
- [ ] Docker installed
- [ ] Create `Dockerfile`
- [ ] Create `.dockerignore`
- [ ] Test locally

## 🔒 Production Considerations

### Security
- [ ] Remove debug mode
- [ ] Validate all user inputs
- [ ] Add rate limiting if needed
- [ ] Use HTTPS in production
- [ ] Secure API keys (if any)
- [ ] Add authentication (if needed)

### Performance
- [ ] Model file size optimized
- [ ] Images optimized
- [ ] CSS minified (optional)
- [ ] Caching enabled for predictions
- [ ] Set appropriate memory limits

### Monitoring
- [ ] Set up logging
- [ ] Monitor error rates
- [ ] Track prediction volumes
- [ ] Monitor response times
- [ ] Set up alerts

### Backup
- [ ] Backup trained model
- [ ] Backup data files
- [ ] Backup configuration
- [ ] Document deployment steps

## 📊 Performance Targets

### Expected Metrics
- **Page Load:** < 3 seconds
- **Prediction Time:** < 1 second
- **Memory Usage:** < 500 MB
- **Uptime:** > 99%

### Optimization Tips
1. Use `@st.cache_data` for data loading
2. Use `@st.cache_resource` for model loading
3. Minimize large file operations
4. Optimize image sizes

## 🐛 Common Deployment Issues

### Issue: Port already in use
**Solution:**
```bash
# Use different port
streamlit run app.py --server.port 8502
```

### Issue: Model file too large for GitHub
**Solution:**
- Use Git LFS
- Store on cloud storage (S3, Google Drive)
- Download on startup

### Issue: Memory errors on cloud
**Solution:**
- Reduce model complexity
- Use smaller dataset for demo
- Upgrade to higher tier

### Issue: Slow predictions
**Solution:**
- Cache model in memory
- Use `@st.cache_resource`
- Pre-load encoders

## 📱 Mobile Optimization

### Testing
- [ ] Test on mobile browser
- [ ] Check responsive design
- [ ] Verify touch interactions
- [ ] Test form inputs
- [ ] Check chart rendering

### Improvements
- [ ] Larger touch targets
- [ ] Simplified navigation
- [ ] Mobile-first forms
- [ ] Optimized images

## 🎯 Post-Deployment

### Verification
- [ ] Test from different devices
- [ ] Test from different networks
- [ ] Verify all features work
- [ ] Check analytics tracking
- [ ] Test error scenarios

### Documentation
- [ ] Update README with live URL
- [ ] Document deployment process
- [ ] Create user guide
- [ ] Share access credentials

### Monitoring
- [ ] Set up uptime monitoring
- [ ] Configure error tracking
- [ ] Monitor user feedback
- [ ] Track usage metrics

## 🎉 Launch!

### Pre-Launch
- [ ] Final testing complete
- [ ] Documentation updated
- [ ] Team informed
- [ ] Backup created

### Launch Day
- [ ] Deploy to production
- [ ] Verify deployment
- [ ] Announce launch
- [ ] Monitor closely

### Post-Launch
- [ ] Gather user feedback
- [ ] Monitor performance
- [ ] Fix issues quickly
- [ ] Plan improvements

## 📞 Support

### Getting Help
- Check error logs
- Review documentation
- Test locally first
- Search for similar issues

### Resources
- Streamlit docs: docs.streamlit.io
- GitHub issues
- Stack Overflow
- Community forums

---

**You're ready to deploy! 🚀**

Remember:
1. ✅ Test locally first
2. ✅ Keep backups
3. ✅ Monitor after launch
4. ✅ Iterate based on feedback

Good luck with your deployment! 🎉
