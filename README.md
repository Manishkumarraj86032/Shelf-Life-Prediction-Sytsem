# Shelf Life Prediction System

This project predicts the shelf life of perishable items using a combination of the **Arrhenius equation** (scientific modeling of spoilage processes) and a **VGG16-based classification model** for detecting freshness levels. The system enables real-time predictions of freshness and remaining shelf life based on environmental conditions like temperature.


# The Role of the Arrhenius Equation

The Arrhenius equation is key to understanding the relationship between temperature and reaction rates, which directly impacts the spoilage of perishable goods. Here's how it works in the context of shelf life:
---
   ![Alt text](https://cdn1.byjus.com/wp-content/uploads/2015/12/Arrhenius-Equation-1.png "Optional title")
---
---
# Why Accurate?:

    The equation captures the exponential increase in reaction rates as temperature rises. This is critical because spoilage processes accelerate significantly at higher temperatures, reducing shelf life.

# Application in Shelf Life:

    By analyzing the reaction rate constant kk under different temperatures, the remaining shelf life can be estimated by determining how close the spoilage process is to reaching its threshold.
---

---

## Features

- **Freshness Classification**:
  - Uses a fine-tuned **VGG16 model** to classify the freshness of perishable items into categories (e.g., Fresh, Moderately Fresh, Spoiled).
  
- **Shelf Life Estimation**:
  - Implements the **Arrhenius equation** to calculate the time remaining until spoilage under given temperature conditions.

- **Integration**:
  - Combines freshness classification with scientific modeling for accurate shelf life predictions.

---

## Frontend Modernization

A new React + Tailwind frontend has been added under `frontend/`.

To run the modern UI locally:

1. Open a terminal in `Shelflife-main/Shelflife-main/frontend`
2. Run `npm install`
3. Run `npm run dev`

To build the production frontend:

1. Run `npm run build`
2. The built files are generated in `frontend/dist`
3. If the React build exists, the Flask backend will serve it automatically from the root path `/`

### Frontend dependencies
- `react`
- `react-dom`
- `framer-motion`
- `lucide-react`
- `react-toastify`
- `tailwindcss`
- `vite`
- `@vitejs/plugin-react`
- `postcss`
- `autoprefixer`

## Project Structure

```plaintext
app/
├── model/
│   ├── New2Freshness50...  # Trained VGG16 model file for freshness classification
├── templates/
│   ├── index.html          # UI template for interacting with the application
├── __init__.py             # Flask application initialization
├── helpers.py              # Contains the Arrhenius equation logic
├── models.py               # Defines the structure for working with the trained model
├── routes.py               # Defines API routes for freshness and shelf life prediction
.env                        # Environment variables
.gitignore                  # Files to be ignored by Git
config.py                   # Configuration settings
README.md                   # Documentation
requirements.txt            # Python dependencies
wsgi.py                     # WSGI entry point for deployment


