# Quick Deployment Guide - Vercel

## Steps to Deploy to Vercel:

1. **Create a GitHub repository:**

   ```bash
   cd "ZerosOfFunctionSolverAssignment"
   git init
   git add .
   git commit -m "Initial commit - ZOF Solver"
   ```

2. **Push to GitHub:**

   - Create a new repository on GitHub.com
   - Follow the instructions to push your local repo:

   ```bash
   git remote add origin https://github.com/yourusername/ZOF_Project.git
   git branch -M main
   git push -u origin main
   ```

3. **Deploy on Vercel:**

   - Go to https://vercel.com
   - Click "Add New" → "Project"
   - Import your GitHub repository
   - Vercel will auto-detect the configuration from `vercel.json`
   - Click "Deploy"
   - Wait for deployment to complete (~2-3 minutes)

4. **Get your URL:**

   - Vercel will provide a URL like: `https://zof-project-xxx.vercel.app`
   - Copy this URL

5. **Update ZOF_hosted_webGUI_link.txt:**
   - Add your name, matric number, and the Vercel URL
   - Add your GitHub repository URL

## Files Already Configured:

✓ `vercel.json` - Vercel deployment configuration
✓ `requirements.txt` - Python dependencies
✓ `app.py` - Flask application
✓ All templates and static files

## Testing Before Deploy:

```bash
# Install dependencies
pip install -r requirements.txt

# Test locally
python app.py
# Visit http://localhost:5000
```

## Common Issues:

**If deployment fails:**

- Check that `vercel.json` exists
- Ensure `requirements.txt` has all dependencies
- Check Vercel logs for specific errors

**If app doesn't work:**

- Verify all files are committed to GitHub
- Check that templates/ and static/ folders are included
- Review Vercel function logs

## Alternative: Deploy via Vercel CLI

```bash
npm install -g vercel
cd ZerosOfFunctionSolverAssignment
vercel --prod
```
