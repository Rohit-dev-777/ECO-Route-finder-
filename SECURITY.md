# Security Documentation

## API Key Management

This project follows security best practices for handling sensitive information like API keys.

### 🔒 How API Keys Are Secured

1. **Environment Variables**: All API keys are stored in environment variables, not hardcoded in the source code
2. **Git Ignore**: The `.env` file containing actual API keys is excluded from Git tracking
3. **Example Files**: Only example configuration files (without real keys) are committed to the repository
4. **Secure Input**: The setup script uses `getpass` for secure password/key input

### 📁 Files Structure

```
├── .env                    # Real API keys (NOT committed to Git)
├── env.example            # Example configuration (committed to Git)
├── config.py              # Configuration loader
├── api_utils.py           # API key utilities
├── setup_env.py           # Interactive setup script
└── .gitignore             # Excludes .env from Git
```

### 🚀 Setting Up API Keys

#### Option 1: Interactive Setup (Recommended)
```bash
python setup_env.py
```

#### Option 2: Manual Setup
1. Copy the example file: `cp env.example .env`
2. Edit `.env` with your actual API keys
3. Never commit the `.env` file to Git

### 🔑 Required API Keys

| Service | Purpose | How to Get |
|---------|---------|------------|
| OpenRouteService | Route optimization and mapping | [Free signup](https://openrouteservice.org/dev/#/signup) |

### ⚠️ Security Best Practices

1. **Never commit API keys to Git**
   - The `.env` file is in `.gitignore`
   - Only example files are committed

2. **Use environment variables**
   - Keys are loaded from environment variables
   - No hardcoded secrets in source code

3. **Secure key storage**
   - Use `getpass` for secure input
   - Keys are not logged or displayed

4. **Regular key rotation**
   - Rotate API keys periodically
   - Monitor API usage for unusual activity

### 🛡️ Validation

The application validates that required API keys are present before starting:

```python
from config import Config
Config.validate_config()  # Raises error if keys are missing
```

### 🔍 Troubleshooting

If you get API key errors:

1. **Check if `.env` file exists**
   ```bash
   ls -la .env
   ```

2. **Validate configuration**
   ```bash
   python setup_env.py
   ```

3. **Check environment variables**
   ```bash
   python -c "from config import Config; print(Config.ORS_API_KEY)"
   ```

### 📞 Reporting Security Issues

If you discover a security vulnerability:

1. **DO NOT** create a public issue
2. **DO** contact the maintainers privately
3. **DO** provide detailed information about the vulnerability

### 🔄 Key Rotation

To rotate API keys:

1. Update your `.env` file with new keys
2. Restart the application
3. Monitor for any issues
4. Update team members about the change

### 📋 Security Checklist

- [ ] `.env` file is not committed to Git
- [ ] API keys are stored in environment variables
- [ ] No hardcoded secrets in source code
- [ ] Setup script uses secure input methods
- [ ] Configuration validation is in place
- [ ] CORS is properly configured
- [ ] Database credentials are secured
- [ ] Logs don't contain sensitive information
