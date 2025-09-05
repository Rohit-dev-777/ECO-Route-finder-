# EcoEats - Eco-Friendly Food Delivery Platform

A modern web application designed to address the inefficiencies and environmental impact of traditional food delivery services.

## Problem Statement

Traditional food delivery services like Zomato face inefficiencies due to:
- Redundant travel with each rider independently picking up and delivering food
- High fuel consumption leading to increased carbon emissions
- Uneven workload distribution among delivery personnel
- Increased delivery times and higher operational costs
- Excessive vehicle movement contributing to traffic congestion

## Our Solution

EcoEats implements intelligent route optimization and a collaborative delivery model to:
- Minimize travel distance and reduce carbon footprint
- Create a more efficient delivery network that optimizes resources
- Decrease average delivery time while maintaining food quality
- Lower operational costs for restaurants and delivery services
- Promote the use of eco-friendly transportation options

## Project Structure

```
├── public/            # Public assets and HTML
├── src/               # Source code
│   ├── components/    # React components
│   ├── assets/        # Images and other assets
│   └── styles/        # CSS files
├── package.json       # Project dependencies and scripts
└── README.md          # Project documentation
```

## Getting Started

### Prerequisites
- Node.js (v14 or higher)
- Python (v3.8 or higher)
- MySQL Server
- npm or yarn

### Quick Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ecoeats.git
   cd ecoeats
   ```

2. **Set up environment variables**
   ```bash
   python setup_env.py
   ```
   This interactive script will help you create a `.env` file with your API keys and configuration.

3. **Install dependencies**
   ```bash
   # Install Python dependencies
   pip install -r requirements.txt
   
   # Install Node.js dependencies
   npm install
   ```

4. **Start the application**
   ```bash
   # Terminal 1 - Start Backend
   python server.py
   
   # Terminal 2 - Start Frontend
   npm start
   ```

5. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:5000

### Manual Environment Setup

If you prefer to set up environment variables manually:

1. Copy the example environment file:
   ```bash
   cp env.example .env
   ```

2. Edit `.env` file with your actual API keys and configuration

3. Required API Keys:
   - **OpenRouteService API Key**: Get a free key from [OpenRouteService](https://openrouteservice.org/dev/#/signup)

## Technologies Used

- React.js - Frontend library
- React Router - Navigation
- CSS - Styling

## Features

- Responsive design that works on all device sizes
- Modern, intuitive user interface
- Clear presentation of our mission and solution
- Detailed explanation of the problem we're solving

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details. 