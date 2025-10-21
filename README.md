# Data Scrapping Studio - AI-Powered Web Scraping Platform

![Data Scrapping Studio Logo](https://img.shields.io/badge/Data%20Scrapping-AI%20Web%20Scraping-green?style=for-the-badge&logo=python)

## 🚀 Project Overview

**Data Scrapping Studio** is an advanced AI-powered web scraping platform that leverages OpenAI's cutting-edge web search capabilities to extract structured data from websites. Built with a user-friendly Gradio interface, the platform specializes in scraping business directories, review sites, and company listings to extract valuable information like reviewer details, company profiles, and contact information. The system uses intelligent prompt engineering and dynamic parsing to convert unstructured web data into clean, downloadable datasets.

### Key Features
- **AI-Powered Web Scraping**: Uses OpenAI's web_search tool for intelligent data extraction
- **Custom Prompt Engineering**: Fully customizable scraping instructions with template variables
- **Multiple Data Formats**: Automatic parsing of JSON, pipe-separated, and CSV formats
- **Interactive Web Interface**: Beautiful Gradio UI for easy operation
- **Real-time Processing**: Live scraping with progress tracking and status updates
- **Export Capabilities**: Download results in CSV and Excel formats
- **Dynamic Table Generation**: Adaptive table structure based on scraped data
- **Error Handling**: Robust error management and fallback mechanisms

## 🏗️ Working Principle

### System Architecture Overview

Data Scrapping Studio follows a streamlined architecture optimized for AI-powered web scraping:

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERFACE LAYER                     │
├─────────────────────────────────────────────────────────────┤
│  Gradio Web Interface (Auto Port)                          │
│  ├── Input Forms (URL, API Key, Model, Prompt)             │
│  ├── Scraping Controls (Scrape, Clear, Export)             │
│  ├── Results Display (Raw Output, Parsed Table)            │
│  ├── Download Management (CSV, Excel Export)               │
│  └── Status Tracking (Progress, Errors, Notes)             │
└─────────────────────────────────────────────────────────────┘
                              │ Python Function Calls
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   PROCESSING LAYER                          │
├─────────────────────────────────────────────────────────────┤
│  Python Backend Logic                                      │
│  ├── OpenAI API Integration                                │
│  ├── Prompt Template Processing                            │
│  ├── Dynamic Data Parsing Engine                           │
│  ├── File Generation & Export                              │
│  └── Error Handling & Validation                           │
└─────────────────────────────────────────────────────────────┘
                              │
                ┌─────────────┼─────────────┐
                │             │             │
                ▼             ▼             ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│   AI SERVICES   │ │  DATA PROCESSING│ │  FILE STORAGE   │
│     LAYER       │ │      LAYER      │ │      LAYER      │
├─────────────────┤ ├─────────────────┤ ├─────────────────┤
│ OpenAI API      │ │ Pandas          │ │ Temporary Files │
│ ├── GPT Models  │ │ Dynamic Parsing │ │ CSV Generation  │
│ └── Web Search  │ │ JSON Processing │ │ Excel Export    │
│     Tool        │ │ CSV Processing  │ │ Auto Cleanup    │
└─────────────────┘ │ Table Formatting│ └─────────────────┘
                    └─────────────────┘
```

### Core Logic Flow

1. **Input Configuration**
   - User provides target URL (default: Clutch.co business listings)
   - Optional OpenAI API key (or uses environment variable)
   - Selectable AI model (default: GPT-5)
   - Custom prompt with template variables

2. **AI-Powered Scraping Process**
   - System processes custom prompt with URL substitution
   - OpenAI API called with web_search tool enabled
   - AI navigates website and extracts requested information
   - Intelligent content extraction based on prompt instructions

3. **Dynamic Data Parsing Pipeline**
   - Raw AI output analyzed for data format (JSON, pipe-separated, CSV)
   - Automatic format detection and parsing
   - Dynamic table generation with adaptive columns
   - Error handling for malformed data

4. **Results Management**
   - Parsed data displayed in interactive table
   - Raw output preserved for debugging
   - Export options for CSV and Excel formats
   - Temporary file management with automatic cleanup

## 🛠️ Tech Stack

### Core Technologies
- **Python 3.8+** - Core programming language
- **Gradio** - Interactive web interface framework
- **OpenAI API** - AI-powered web scraping with web_search tool
- **Pandas** - Data manipulation and analysis
- **JSON** - Data format processing

### Data Processing Libraries
- **Pandas** - DataFrame operations and data manipulation
- **OpenPyXL** - Excel file generation and processing
- **StringIO/BytesIO** - In-memory file operations
- **Tempfile** - Temporary file management

### AI & External Services
- **OpenAI API**
  - GPT models (GPT-4, GPT-5) for intelligent scraping
  - Web Search tool for live website access
  - Custom prompt processing
- **Web Search Integration** - Real-time website crawling and data extraction

### File Processing
- **CSV Export** - Structured data export in CSV format
- **Excel Export** - Advanced spreadsheet generation with formatting
- **Dynamic Parsing** - Automatic format detection (JSON, pipe-separated, CSV)

### Development Tools
- **OS Module** - Operating system interface
- **Tempfile** - Secure temporary file handling
- **JSON** - Data serialization and parsing
- **Regular Expressions** - Text processing and validation

### Security Features
- **API Key Management** - Secure API key handling with environment variable support
- **Input Validation** - Prompt sanitization and URL validation
- **Temporary Storage** - Secure file processing with automatic cleanup
- **Error Handling** - Comprehensive error management and user feedback

## 📦 Installation Guide

### Prerequisites

Ensure you have the following installed on your system:
- **Python 3.8 or higher**
- **pip** (Python package installer)
- **OpenAI API key** (required for web scraping functionality)
- **Project files** available locally

### Step 1: Project Setup

Navigate to your project directory:
```bash
cd "Data Scrapping"
```

### Step 2: Python Environment Setup

1. **Create a virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   Required packages include:
   - Gradio for web interface
   - OpenAI SDK for AI integration
   - Pandas for data processing
   - OpenPyXL for Excel export

### Step 3: Environment Configuration

**IMPORTANT**: Create a `.env` file for secure API key management.

Create `.env` file with the following content:

```bash
# =====================================================
# Data Scrapping Studio - Environment Configuration
# =====================================================

# OpenAI API Configuration (REQUIRED)
# Get your API key from: https://platform.openai.com/account/api-keys
OPENAI_API_KEY=your_openai_api_key_here

# Application Configuration
DEFAULT_MODEL=gpt-4o-mini
DEFAULT_LISTING_URL=https://clutch.co/it-services/cloud

# Gradio Configuration
GRADIO_SERVER_NAME=127.0.0.1
GRADIO_SERVER_PORT=7860
GRADIO_SHARE=False

# File Processing Configuration
MAX_FILE_SIZE=10485760  # 10MB in bytes
TEMP_DIR=./temp

# =====================================================
# SETUP INSTRUCTIONS:
# =====================================================
# 1. Get OpenAI API key from platform.openai.com
# 2. Update OPENAI_API_KEY with your actual key
# 3. Optionally customize default model and URL
# 4. Never commit this file to version control!
```

## ⚙️ Configuration

### OpenAI API Configuration

**API Integration:**
- **Models Supported**: GPT-4, GPT-4o-mini, GPT-5
- **Web Search Tool**: Enabled for real-time website access
- **API Key**: Configurable via environment variable or UI input
- **Rate Limits**: Respects OpenAI API rate limits and quotas

### Scraping Configuration

**Default Settings:**
- **Target URL**: Clutch.co business listings
- **Output Format**: JSON array or pipe-separated table
- **Data Structure**: Company name, reviewer details, profile URLs
- **Customization**: Fully customizable prompts with template variables

### File Processing Configuration

- **Supported Export Formats**: CSV, Excel (.xlsx)
- **Data Parsing**: Automatic format detection (JSON, pipe-separated, CSV)
- **Temporary Storage**: Secure temporary file processing
- **File Cleanup**: Automatic cleanup of temporary files

### Interface Configuration

- **Web Interface**: Gradio-powered interactive UI
- **Auto Port**: Automatically selects available port
- **Real-time Updates**: Live progress tracking and status updates
- **Responsive Design**: Works on desktop and mobile browsers

## 🚀 How to Start This Project Locally

### Complete Local Setup Guide

Follow these step-by-step instructions to run Data Scrapping Studio on your local system:

#### Step 1: Prerequisites Check
Before starting, ensure you have:
- **Python 3.8+** installed (`python --version`)
- **OpenAI API account** with valid API key
- **Code editor** (VS Code, PyCharm, etc.)
- **Project files** downloaded to your local system

#### Step 2: Project Setup

1. **Navigate to Project Directory:**
   ```bash
   cd "Data Scrapping"
   ```

2. **Python Environment Setup:**
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate virtual environment
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   
   # Install dependencies
   pip install gradio openai pandas openpyxl python-dotenv
   ```

#### Step 3: Environment Configuration

1. **Create Environment File:**
   ```bash
   # Create .env file
   touch .env  # Linux/macOS
   # OR create .env file manually in Windows
   ```

2. **Add Environment Variables to .env:**
   ```bash
   # OpenAI API Configuration (REQUIRED)
   OPENAI_API_KEY=your_openai_api_key_here
   
   # Application Defaults
   DEFAULT_MODEL=gpt-4o-mini
   DEFAULT_LISTING_URL=https://clutch.co/it-services/cloud
   
   # Gradio Configuration
   GRADIO_SERVER_NAME=127.0.0.1
   GRADIO_SERVER_PORT=7860
   GRADIO_SHARE=False
   ```

#### Step 4: Start the Application

1. **Run the Scraping Application:**
   ```bash
   # With virtual environment activated
   python app.py
   ```
   ✅ Application will run on `http://localhost:7860` (or auto-selected port)

#### Step 5: Access the Application

1. **Open Your Browser:**
   Navigate to the URL shown in terminal (typically `http://localhost:7860`)

2. **First Time Setup:**
   - Enter your OpenAI API key (or leave blank if set in .env)
   - Select AI model (GPT-4, GPT-5, etc.)
   - Enter target URL for scraping
   - Customize scraping prompt or use default
   - Click "Scrape" to start data extraction
   - Download results in CSV or Excel format

### Quick Start Commands (Summary)

```bash
# Navigate to project directory first
cd "Data Scrapping"

# Setup and run
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
pip install gradio openai pandas openpyxl python-dotenv
python app.py

# Open browser: http://localhost:7860 (or shown URL)
```

### Verification Steps

✅ **Application Running**: Check terminal for Gradio server URL  
✅ **Web Interface**: Open browser to access scraping interface  
✅ **API Connection**: Test with sample scraping operation  
✅ **Export Functions**: Verify CSV and Excel download capabilities  

## 🚀 Execution Steps

### Development Environment

For ongoing development work:

1. **Hot Reloading**: Gradio supports automatic reloading during development
2. **Debugging**: Use Python debugger and print statements for troubleshooting
3. **API Testing**: Test different OpenAI models and prompt variations
4. **Data Validation**: Verify parsing accuracy with different website structures

### Production Environment

1. **Configure Production Settings:**
   - Set `GRADIO_SHARE=True` for public access
   - Use production OpenAI API keys
   - Configure proper server hosting

2. **Deploy Application:**
   ```bash
   pip install -r requirements.txt
   python app.py
   ```

## 📖 Usage Guide

### Getting Started

1. **Access the Interface:**
   - Visit the Gradio web interface URL
   - Review the clean, intuitive scraping dashboard
   - Understand the input fields and options

2. **Configure Scraping Parameters:**
   - **API Key**: Enter OpenAI API key or use environment variable
   - **Model Selection**: Choose from available GPT models
   - **Target URL**: Enter website URL for scraping
   - **Custom Prompt**: Write specific extraction instructions

### Core Features

**Web Scraping:**
- **AI-Powered Extraction**: Uses OpenAI's web_search tool for intelligent scraping
- **Custom Prompts**: Fully customizable extraction instructions
- **Template Variables**: Use `{listing_url}` placeholder in prompts
- **Multiple Formats**: Supports JSON, pipe-separated, and CSV output

**Data Processing:**
- **Dynamic Parsing**: Automatic format detection and conversion
- **DataFrame Generation**: Converts raw data to structured tables
- **Column Adaptation**: Table columns adapt based on scraped content
- **Data Validation**: Error handling for malformed data

**Export Management:**
- **CSV Export**: Download structured data in CSV format
- **Excel Export**: Generate formatted Excel spreadsheets
- **Temporary Files**: Secure file processing with automatic cleanup
- **Batch Processing**: Handle multiple scraping operations

### Default Scraping Template

The platform comes with a pre-configured template for scraping business directories:

**Default Target**: Clutch.co Cloud Consulting Companies
**Default Extraction**: Company details and reviewer information
**Output Format**: 
```
cloud_company_name | reviewer_name | reviewer_designation | reviewer_company | provider_profile_url
```

### Custom Prompt Examples

**Example 1: Company Information**
```
Go to {listing_url} and extract all company listings with:
company_name | location | rating | services | contact_email
```

**Example 2: Product Reviews**
```
Scrape {listing_url} for product reviews including:
product_name | reviewer_name | rating | review_text | review_date
```

**Example 3: Contact Information**
```
Extract contact details from {listing_url}:
company_name | phone | email | address | website
```

### Navigation

- **Input Section**: Configure API key, model, URL, and custom prompts
- **Action Buttons**: Scrape data, clear results, export files
- **Results Display**: View raw output and parsed table data
- **Download Area**: Access CSV and Excel export options
- **Status Panel**: Monitor scraping progress and error messages

## 🚀 Deployment Instructions

### Option 1: Hugging Face Spaces Deployment

1. **Prepare for Deployment:**
   ```bash
   # Create requirements.txt
   echo "gradio==4.8.0" > requirements.txt
   echo "openai==1.3.5" >> requirements.txt
   echo "pandas==2.1.1" >> requirements.txt
   echo "openpyxl==3.1.2" >> requirements.txt
   ```

2. **Deploy to Hugging Face:**
   - Create new Space on Hugging Face
   - Upload app.py and requirements.txt
   - Set environment variables in Space settings
   - Deploy automatically

### Option 2: Railway Deployment

1. **Prepare for Deployment:**
   ```bash
   # Create Procfile
   echo "web: python app.py" > Procfile
   
   # Create railway.json
   echo '{"build": {"command": "pip install -r requirements.txt"}, "deploy": {"command": "python app.py"}}' > railway.json
   ```

2. **Deploy to Railway:**
   - Connect GitHub repository to Railway
   - Configure OPENAI_API_KEY in environment variables
   - Deploy automatically on push

### Option 3: Render Deployment

1. **Backend Deployment:**
   - Create new Web Service on Render
   - Set build command: `pip install -r requirements.txt`
   - Set start command: `python app.py`
   - Configure environment variables

### Option 4: Docker Deployment

1. **Create Dockerfile:**
   ```dockerfile
   FROM python:3.9-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY app.py .
   EXPOSE 7860
   CMD ["python", "app.py"]
   ```

2. **Build and Run:**
   ```bash
   docker build -t data-scrapping-studio .
   docker run -p 7860:7860 -e OPENAI_API_KEY=your_key data-scrapping-studio
   ```

## 🔧 Troubleshooting

### Common Issues and Solutions

**1. OpenAI API Connection Errors**
```
Error: OpenAI API call failed
```
**Solution:**
- Verify OpenAI API key is valid and active
- Check API key has sufficient credits
- Ensure web_search tool is enabled for your account
- Test with different AI models

**2. Web Scraping Failures**
```
Error: Failed to extract data from website
```
**Solution:**
- Check target URL is accessible and valid
- Verify website allows scraping (check robots.txt)
- Try different prompt formulations
- Test with simpler websites first

**3. Data Parsing Issues**
```
Error: Could not parse scraped data
```
**Solution:**
- Review raw output for format issues
- Adjust custom prompt for clearer data structure
- Try different output format specifications (JSON vs pipe-separated)
- Check for special characters in scraped content

**4. Gradio Interface Problems**
```
Error: Gradio interface not loading
```
**Solution:**
- Check Python virtual environment is activated
- Verify all dependencies are installed correctly
- Try different port if 7860 is occupied
- Clear browser cache and refresh

**5. File Export Failures**
```
Error: Cannot download CSV/Excel file
```
**Solution:**
- Ensure scraped data is not empty
- Check temporary file permissions
- Verify pandas and openpyxl are installed
- Try refreshing the interface

**6. Environment Variable Issues**
```
Error: API key not found
```
**Solution:**
- Verify .env file exists in project directory
- Check OPENAI_API_KEY is set correctly
- Restart application after .env changes
- Use UI input as fallback for API key

**7. Memory or Performance Issues**
```
Error: Out of memory or slow processing
```
**Solution:**
- Reduce scope of scraping requests
- Use more efficient AI models (gpt-4o-mini)
- Process smaller datasets at a time
- Check system memory availability

### Performance Optimization

**1. API Efficiency:**
- Use appropriate AI models for task complexity
- Optimize prompt length and specificity
- Implement retry logic for failed requests
- Monitor API usage and costs

**2. Data Processing:**
- Optimize pandas operations for large datasets
- Use efficient parsing algorithms
- Implement data validation and cleaning
- Add progress indicators for long operations

**3. Interface Performance:**
- Optimize Gradio component rendering
- Use lazy loading for large result tables
- Implement pagination for extensive datasets
- Add caching for repeated operations

### Logging and Monitoring

**Enable Debug Logging:**
```python
# Add to app.py
import logging
logging.basicConfig(level=logging.DEBUG)
```

**Monitor Usage:**
- Track OpenAI API usage and costs
- Log successful vs failed scraping attempts
- Monitor data parsing accuracy
- Set up alerts for service availability

## 🚀 Future Improvements

### Feature Expansions

1. **Advanced Scraping Capabilities**
   - Multi-page scraping with pagination support
   - Scheduled scraping with automation
   - Real-time data monitoring and alerts
   - Batch URL processing

2. **Enhanced Data Processing**
   - Data cleaning and validation tools
   - Advanced filtering and search capabilities
   - Data deduplication and merging
   - Custom data transformation pipelines

3. **AI Enhancements**
   - Multi-model support for different scraping tasks
   - Intelligent prompt optimization
   - Content summarization and analysis
   - Automated data quality scoring

4. **Integration Features**
   - Database integration (PostgreSQL, MongoDB)
   - API endpoint creation for scraped data
   - Webhook support for real-time notifications
   - Third-party platform integrations

### Technical Improvements

1. **Scalability Features**
   - Distributed scraping with multiple workers
   - Queue system for large scraping jobs
   - Cloud storage integration
   - Load balancing for high traffic

2. **Security Enhancements**
   - User authentication and authorization
   - Rate limiting and abuse prevention
   - Data encryption and privacy protection
   - Audit logging and compliance features

3. **User Experience**
   - Advanced prompt templates library
   - Visual prompt builder interface
   - Data visualization and analytics
   - Collaborative scraping projects

### Advanced Capabilities

1. **Machine Learning Integration**
   - Predictive scraping based on historical patterns
   - Automated data quality assessment
   - Intelligent error recovery
   - Content classification and tagging

2. **Enterprise Features**
   - Multi-user support with role management
   - Enterprise API access
   - Custom model fine-tuning
   - Advanced reporting and analytics

## 📄 License & Credits

### License

This project is created for educational and commercial purposes. All rights reserved.

**Usage Rights:**
- ✅ Personal and educational use
- ✅ Commercial deployment with proper attribution
- ✅ Modification and customization
- ❌ Redistribution without permission
- ❌ Misuse for illegal scraping activities

### Credits and Acknowledgments

**Core Technologies:**
- **Gradio** - Gradio Team - Interactive ML Interface Framework
- **OpenAI** - OpenAI Inc. - AI Services (GPT Models, Web Search)
- **Pandas** - PyData Community - Data Analysis Library
- **Python** - Python Software Foundation - Programming Language

**AI Services:**
- **OpenAI API** - Web search tool and language models
- **GPT Models** - Intelligent content extraction and processing
- **Web Search Integration** - Real-time website access

**Development Tools:**
- **OpenPyXL** - Excel file processing
- **Tempfile** - Secure temporary file handling
- **JSON** - Data serialization and parsing

### Contributors

- **Primary Developer**: Data Scrapping Studio Team
- **Project Type**: AI-Powered Web Scraping Platform
- **Development Period**: 2024
- **Version**: 1.0

### Third-Party Services

**API Providers:**
- OpenAI Platform (GPT Models, Web Search API)
- Gradio Cloud (Interface Hosting)

**Open Source Libraries:**
This project builds upon numerous open-source libraries and frameworks. We acknowledge and thank all contributors to these projects.

### Ethical Considerations

**Responsible Scraping:**
- Respect website terms of service
- Follow robots.txt guidelines
- Implement rate limiting
- Obtain necessary permissions for commercial use

**Data Privacy:**
- Handle scraped data responsibly
- Respect user privacy and GDPR compliance
- Secure storage and transmission
- Proper data retention policies

### Support and Contact

For technical support, feature requests, or business inquiries:
- **Documentation**: Refer to this README for comprehensive guidance
- **Issues**: Report bugs and feature requests
- **Community**: Join discussions about web scraping best practices

---

**Built with ❤️ using AI and modern Python technologies**

*Data Scrapping Studio - Transforming web data extraction through artificial intelligence*
