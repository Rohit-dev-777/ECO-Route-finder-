# Contributing to EcoEats

Thank you for your interest in contributing to EcoEats! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

### 1. Fork the Repository
- Click the "Fork" button on the GitHub repository page
- Clone your forked repository to your local machine

### 2. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
```

### 3. Make Your Changes
- Write clean, well-documented code
- Follow the coding standards outlined below
- Add tests for new features
- Update documentation as needed

### 4. Commit Your Changes
```bash
git add .
git commit -m "feat: add new feature description"
```

### 5. Push and Create a Pull Request
```bash
git push origin feature/your-feature-name
```

## 📋 Development Guidelines

### Code Style

#### Python (Backend)
- Follow PEP 8 style guide
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions small and focused

```python
def calculate_optimal_route(locations):
    """
    Calculate the optimal route for given locations.
    
    Args:
        locations (list): List of location coordinates
        
    Returns:
        list: Optimized route coordinates
    """
    # Implementation here
    pass
```

#### JavaScript/React (Frontend)
- Use ESLint configuration
- Follow React best practices
- Use functional components with hooks
- Implement proper error handling

```javascript
const DeliveryMap = ({ locations, onLocationClick }) => {
  const [selectedLocation, setSelectedLocation] = useState(null);
  
  const handleLocationClick = (location) => {
    setSelectedLocation(location);
    onLocationClick?.(location);
  };
  
  return (
    <div className="delivery-map">
      {/* Component implementation */}
    </div>
  );
};
```

### Commit Message Format
Use conventional commit format:
```
type(scope): description

[optional body]

[optional footer]
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Adding tests
- `chore`: Maintenance tasks

Examples:
```
feat(route): add A* algorithm for pathfinding
fix(auth): resolve login validation issue
docs(readme): update installation instructions
```

## 🧪 Testing

### Python Tests
```bash
# Run all tests
python -m pytest

# Run with coverage
python -m pytest --cov=.

# Run specific test file
python -m pytest tests/test_routes.py
```

### React Tests
```bash
# Run all tests
npm test

# Run tests in watch mode
npm test -- --watch

# Run tests with coverage
npm test -- --coverage
```

## 📁 Project Structure

```
ecoeats/
├── src/                    # React frontend
│   ├── components/        # React components
│   ├── assets/           # Static assets
│   └── styles/           # CSS files
├── public/               # Public assets
├── server.py            # Flask backend
├── config.py            # Configuration
├── api_utils.py         # API utilities
├── requirements.txt     # Python dependencies
├── package.json         # Node.js dependencies
└── tests/               # Test files
```

## 🔧 Development Setup

1. **Clone and setup**
   ```bash
   git clone https://github.com/yourusername/ecoeats.git
   cd ecoeats
   python setup_env.py
   pip install -r requirements.txt
   npm install
   ```

2. **Start development servers**
   ```bash
   # Terminal 1 - Backend
   python server.py
   
   # Terminal 2 - Frontend
   npm start
   ```

3. **Run tests**
   ```bash
   python -m pytest
   npm test
   ```

## 🐛 Reporting Bugs

When reporting bugs, please include:
- Clear description of the issue
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python version, etc.)
- Screenshots if applicable

## 💡 Suggesting Features

When suggesting features:
- Describe the problem you're solving
- Explain your proposed solution
- Provide examples or mockups if possible
- Consider implementation complexity

## 📝 Documentation

- Update README.md for user-facing changes
- Add inline code comments for complex logic
- Update API documentation for backend changes
- Include usage examples

## 🔒 Security

- Never commit API keys or sensitive data
- Follow security best practices
- Report security vulnerabilities privately
- Use environment variables for configuration

## 🎯 Areas for Contribution

### High Priority
- Route optimization algorithms
- Real-time tracking features
- Performance improvements
- Security enhancements

### Medium Priority
- UI/UX improvements
- Additional map features
- Analytics and reporting
- Mobile responsiveness

### Low Priority
- Documentation improvements
- Code refactoring
- Test coverage
- Performance monitoring

## 📞 Getting Help

- Create an issue for bugs or feature requests
- Join our community discussions
- Check existing issues and pull requests
- Review the documentation

## 🙏 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing to making food delivery more sustainable! 🌱

