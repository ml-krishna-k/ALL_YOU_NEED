# Troubleshooting Render Deployment Issues

## Build Error: Pydantic Metadata Generation Failed

### Problem

The build fails with errors related to Pydantic metadata generation, specifically:

```
error: metadata-generation-failed
maturin pep517 write-dist-info
cargo metadata exited with an error
```

### Root Cause

This error occurs when:

1. Python 3.13+ is used with older Pydantic versions
2. Rust toolchain issues in Render's build environment
3. Incompatible package versions

### Solution Applied

#### 1. Fixed Python Version

- Updated `runtime.txt` to use Python 3.11.10 (stable and compatible)
- Added `pythonVersion: 3.11.10` in `render.yaml`

#### 2. Updated Package Versions

- Used version ranges instead of exact versions for better compatibility
- Updated `requirements.txt` with compatible version ranges:
  ```
  fastapi>=0.100.0,<0.110.0
  uvicorn[standard]>=0.20.0,<0.25.0
  gunicorn>=20.0.0,<22.0.0
  openai>=1.0.0,<2.0.0
  pydantic>=2.0.0,<3.0.0
  python-dotenv>=0.19.0,<2.0.0
  python-multipart>=0.0.5,<1.0.0
  ```

#### 3. Enhanced Build Command

- Added `setuptools` and `wheel` upgrade
- Simplified build process to avoid complex dependencies

### Alternative Solutions (if the above doesn't work)

#### Option 1: Use Python 3.10

Update `runtime.txt`:

```
python-3.10.12
```

#### Option 2: Pin to Specific Compatible Versions

Update `requirements.txt`:

```
fastapi==0.104.1
uvicorn[standard]==0.24.0
gunicorn==21.2.0
openai==1.3.5
pydantic==2.4.2
python-dotenv==1.0.0
python-multipart==0.0.6
```

#### Option 3: Use Poetry (if needed)

Create `pyproject.toml`:

```toml
[tool.poetry]
name = "everydayai-backend"
version = "1.0.0"
description = "EverydayAI Backend API"

[tool.poetry.dependencies]
python = "^3.11"
fastapi = "^0.104.1"
uvicorn = {extras = ["standard"], version = "^0.24.0"}
gunicorn = "^21.2.0"
openai = "^1.3.5"
pydantic = "^2.5.0"
python-dotenv = "^1.0.0"
python-multipart = "^0.0.6"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

### Verification Steps

1. **Check Python Version**

   ```bash
   python --version
   # Should show Python 3.11.x
   ```

2. **Test Local Build**

   ```bash
   pip install -r requirements.txt
   python main.py
   ```

3. **Check Dependencies**
   ```bash
   pip list
   # Verify all packages are installed correctly
   ```

### Common Issues and Solutions

#### Issue: "Read-only file system" error

**Solution**: This is a Render build environment issue. The updated build command should resolve this.

#### Issue: "cargo metadata failed"

**Solution**: This is related to Rust dependencies in Pydantic. Using Python 3.11 and compatible versions should fix this.

#### Issue: "maturin failed"

**Solution**: This is a build tool issue. The simplified requirements and Python 3.11 should resolve this.

### Monitoring Deployment

1. **Check Build Logs**

   - Look for successful pip install messages
   - Verify Python version is 3.11.x
   - Check for any remaining errors

2. **Test Health Endpoints**

   ```bash
   curl https://your-app.onrender.com/health
   ```

3. **Monitor Application Logs**
   - Check for any runtime errors
   - Verify all services are starting correctly

### If All Else Fails

1. **Create a Minimal Test App**

   - Start with just FastAPI and basic endpoints
   - Add dependencies one by one
   - Identify which specific package causes issues

2. **Use Docker (Alternative)**

   - Create a `Dockerfile` for more control
   - Use Render's Docker deployment option

3. **Contact Render Support**
   - Provide specific error messages
   - Share your `requirements.txt` and `runtime.txt`
   - Include build logs

### Success Indicators

✅ Build completes without errors
✅ All dependencies install successfully  
✅ Application starts without crashes
✅ Health endpoints return 200 OK
✅ API endpoints respond correctly
