# Alcohol Calculator

This project provides a set of functions and utilities to calculate the amount of alcohol and water needed to dilute a concentration of 96% alcohol to 70% alcohol. It includes various conversion functions and types to handle the calculations.

## 🌐 Web Version

**Try the web calculator online:** [https://jukmr.github.io/alcohol_calculator/](https://jukmr.github.io/alcohol_calculator/)

The web version provides an easy-to-use interface with the same functionality as the Python version. No installation required - just open it in your browser!

### Features

- 📱 Responsive design that works on desktop, tablet, and mobile
- 🧮 Multiple calculation modes:
  - Total volume of 70% alcohol desired
  - Total mass of 70% alcohol desired
  - Available 96% alcohol mass
  - Available 96% alcohol volume
  - Available water mass
- 📊 Real-time results with detailed breakdowns
- 🎨 Modern, clean interface

## 🐍 Python Version

### Installation

To install the dependencies, use [Poetry](https://python-poetry.org/):

```sh
poetry install
```

### Usage

You can run the main script to calculate the needed amounts:

```sh
poetry run python alcohol_calculator/main.py --total_volume 500
```

### Testing

To run the tests, use:

```sh
poetry run pytest
```

## 🚀 Deployment

The web version is automatically deployed to GitHub Pages using GitHub Actions. The deployment happens automatically when changes are pushed to the main branch.

### Setting up GitHub Pages

1. Go to your repository settings
2. Navigate to "Pages" in the left sidebar
3. Under "Source", select "GitHub Actions"
4. The site will be available at `https://yourusername.github.io/alcohol_calculator/`

### Local Development

To run the web version locally:

1. Clone the repository
2. Open `docs/index.html` in your browser
3. Or use a local server:

   ```sh
   cd docs
   python -m http.server 8000
   ```

   Then visit `http://localhost:8000`

## 📁 Project Structure

```text
alcohol_calculator/
├── alcohol_calculator/     # Python source code
├── tests/                  # Python tests
├── docs/                   # Web version files
│   ├── index.html         # Main web page
│   ├── css/
│   │   └── styles.css     # Styling
│   ├── js/
│   │   ├── alcohol-calculator.js  # Core calculation logic
│   │   └── main.js        # UI interactions
│   └── 404.html          # Error page
├── .github/workflows/     # GitHub Actions
├── pyproject.toml         # Python dependencies
└── README.md             # This file
```

## 🧪 How It Works

The calculator converts 96% alcohol (ethanol) to 70% alcohol by calculating the exact amount of water needed for dilution. The calculations are based on:

- **Initial alcohol concentration**: 96%
- **Target alcohol concentration**: 70%
- **Alcohol density**: 0.8 g/ml
- **Water density**: 1.0 g/ml

The formulas account for the different densities of alcohol and water to provide accurate volume and mass measurements.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
