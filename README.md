# Direct MLOps Workshop

This project demonstrates a complete MLOps workflow using Databricks, featuring model training, evaluation, deployment, and batch inference. It includes both interactive presentation notebooks and automated Databricks workflows.

## Project Structure

### Repository Contents

- **`src/`** - Main source code directory
  - **`direct_mlops_workshop/`** - Python module containing shared utilities and configurations
    - `config.py` - Configuration management
    - `metrics.py` - Model evaluation metrics
    - `model_wrapper.py` - Model wrapper for MLflow integration
    - `utils.py` - Utility functions
  - **`example_*.ipynb`** - Interactive presentation notebooks for the workshop
    - `example_00_init.ipynb` - Project initialization and setup
    - `example_01_mlflow_logging.ipynb` - MLflow logging and tracking
    - `example_02_model_serving_feature_store.ipynb` - Model serving and feature store
  - **`01_*.ipynb` to `05_*.ipynb`** - Databricks workflow notebooks for automated ML pipeline
    - `01_preprocessing.ipynb` - Data preprocessing
    - `02_train.ipynb` - Model training
    - `03_evaluate.ipynb` - Model evaluation
    - `04_deploy_serving_endpoint.ipynb` - Model deployment
    - `05_batch_inference.ipynb` - Batch inference
  - **`artifacts/`** - Sample data and model artifacts

- **`resources/`** - Databricks workflow definitions
  - `model_deployment.yml` - Complete ML pipeline workflow configuration

- **`databricks.yml`** - Databricks bundle configuration
- **`pyproject.toml`** - Python project dependencies and configuration

## Setup Instructions

### Prerequisites

#### 1. Install UV Package Manager

UV is a fast Python package installer and resolver. Install it based on your operating system:

**Windows:**
```powershell
# Using PowerShell
irm https://astral.sh/uv/install.ps1 | iex

# Or using pip
pip install uv
```

**macOS:**
```bash
# Using curl
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or using Homebrew
brew install uv

# Or using pip
pip install uv
```

**Linux:**
```bash
# Using curl
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or using pip
pip install uv
```

#### 2. Install Databricks CLI

The Databricks CLI is required for running bundles and deploying to Databricks:

```bash
# Install using pip
pip install databricks-cli

# Or using conda
conda install -c conda-forge databricks-cli
```

Download from: https://docs.databricks.com/dev-tools/cli/databricks-cli.html

### Project Setup

#### 1. Clone and Setup Virtual Environment

```bash
# Clone the repository
git clone <repository-url>
cd direct-mlops-workshop

# Create virtual environment using UV
uv venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Install dependencies
uv sync
```

#### 2. Configure Databricks Connection

**For Bundle Deployment:**
```bash
# Authenticate to your Databricks workspace
databricks configure
```

**For Local Development with Databricks Connect:**

1. Copy the environment template:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` file with your Databricks credentials:
   ```
   DATABRICKS_HOST="https://your-workspace.cloud.databricks.com"
   DATABRICKS_TOKEN="your-personal-access-token"
   DATABRICKS_CLUSTER_ID="your-cluster-id"
   ```

3. **Important:** Ensure your local `databricks-connect` package version matches your remote Databricks cluster runtime version:


#### 3. Configure Databricks Bundle

Edit `databricks.yml` and update the workspace host:
```yaml
targets:
  dev:
    workspace:
      host: https://your-workspace.cloud.databricks.com
```

## Usage

### Interactive Workshop Notebooks

Run the presentation notebooks in order:
1. `src/example_00_init.ipynb` - Project initialization
2. `src/example_01_mlflow_logging.ipynb` - MLflow tracking
3. `src/example_02_model_serving_feature_store.ipynb` - Model serving

### Automated ML Pipeline

Deploy and run the complete ML pipeline:

```bash
# Deploy development version
databricks bundle deploy --target dev

# Deploy production version
databricks bundle deploy --target prod

# Run the pipeline
databricks bundle run
```

The pipeline includes:
- **Data Preprocessing** (`01_preprocessing.ipynb`)
- **Model Training** (`02_train.ipynb`)
- **Model Evaluation** (`03_evaluate.ipynb`)
- **Model Deployment** (`04_deploy_serving_endpoint.ipynb`) - Only if model improved
- **Batch Inference** (`05_batch_inference.ipynb`)

### Workflow Configuration

The ML pipeline is defined in `resources/model_deployment.yml` and includes:
- Scheduled execution (daily at 6:01 AM CET)
- Conditional model deployment (only if model performance improved)
- Email notifications on failure
- ML runtime cluster with single node configuration

## Dependencies

### Core Dependencies
- `catboost>=1.2.8` - Gradient boosting framework
- `databricks-feature-engineering>=0.13.0` - Feature engineering
- `mlflow[databricks]>=3.4.0` - MLflow with Databricks integration
- `pandas>=2.3.2` - Data manipulation
- `scikit-learn>=1.7.2` - Machine learning library

### Development Dependencies
- `databricks-connect>=17.2.0` - Local development with Databricks
- `jupyter>=1.1.1` - Jupyter notebook support
- `python-dotenv>=1.1.1` - Environment variable management

## Additional Resources

- [Databricks Asset Bundles Documentation](https://docs.databricks.com/dev-tools/bundles/index.html)
- [Databricks CLI Documentation](https://docs.databricks.com/dev-tools/cli/databricks-cli.html)
- [Databricks Connect Documentation](https://docs.databricks.com/dev-tools/ide/notebooks/databricks-connect.html)
- [UV Package Manager Documentation](https://docs.astral.sh/uv/)
