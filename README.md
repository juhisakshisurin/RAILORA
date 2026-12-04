# RAILORA — Railway & Metro Transit Companion

Every journey has another way.

## Live App
https://railora-nine.vercel.app

## About
RAILORA is a multimodal travel assistant web application. It connects intercity railway travel with urban metro lines, live train tracking, station facilities, nearby food, layover planning, disruption rescue, Google/Email/Phone OTP authentication, Light/Dark themes, and a multilingual travel assistant.

## Topics
`railway` `metro` `indian-railways` `chennai-metro` `journey-planner` `train-tracking` `multimodal-transit` `travel-assistant` `ai-companion` `flask` `tailwindcss` `sqlite` `vercel` `dark-mode`

## Features
- **Sign Up & Login Gate**: Full-screen authentication supporting Google Account, Email & Password, and Phone Number + 6-digit OTP verification.
- **Left Sidebar Navigation**: Sticky left-hand navigation with responsive mobile drawer and quick user profile controls.
- **Light & Dark Theme Switch**: Instant theme switching across the auth gate, sidebar, dashboard, and train watermark, persisted in browser storage.
- **Dashboard Train Watermark**: Full-bleed Indian Railways locomotive background watermark adapted for both Light and Dark themes.
- **Journey Planner**: Direct and connecting train routes between major stations (MAS, MS, SBC, CBE, MDU, NDLS) with fare sorting.
- **Train Tracking**: Live status, route progression timeline, speed, and platform information.
- **Metro Planner**: Station-to-station route, slab fare calculation, and smart card discount.
- **Train + Metro Multimodal**: Combined door-to-door itinerary with pedestrian buffer guidance.
- **Nearby Food & Stays**: Verified dining options with Pure-Veg filtering and walking distance.
- **Waiting Time Calculator**: Layover planning with mandatory boarding buffer deduction.
- **Disruption Rescue**: Alternate routes and refund guidelines.
- **Station Guide**: Amenities, cloakroom, buggy services, and contacts.
- **Budget Calculator**: Door-to-door trip cost estimator.
- **My Journeys**: Bookmarking routes in browser storage.
- **Passenger Safety**: 24x7 verified emergency numbers (139, 1512, 1090, 112).
- **Multilingual Assistant**: Travel queries answered in English, Tamil, and Hindi.

## Deploy to Vercel

### Option A: 1-Click Import from GitHub (Recommended)
1. Push this repository to your GitHub: `https://github.com/juhisakshisurin/RAILORA`
2. Go to [vercel.com/new](https://vercel.com/new) and sign in with GitHub.
3. Choose the `RAILORA` repository from the list and click **Import**.
4. Leave all settings default (Vercel will automatically read `vercel.json`, `index.html`, and `api/`).
5. Click **Deploy**. Your app will be instantly live on the global Vercel Edge Network at `https://railora.vercel.app`!

### Option B: Deploy via Vercel CLI
Open your terminal in the `RAILORA` project folder and run:
```bash
# 1. Install or run Vercel CLI
npx vercel

# 2. Follow the prompt to authenticate with your Vercel account
# 3. Select project settings (accept defaults: enter to confirm)
# 4. Deploy to production
npx vercel --prod
```

## How to Implement and Run

### 1. Direct Web Preview (No server needed)
Open `index.html` or `railora.html` in Google Chrome or any modern browser.

### 2. Full-Stack Backend Server
Requirements: Python 3.10+

```bash
# Clone the repository
git clone https://github.com/juhisakshisurin/RAILORA.git
cd RAILORA

# Run the Flask backend
cd backend
pip install -r requirements.txt
python app.py
```

Visit `http://localhost:5000` in your web browser.

## Project Structure
- `index.html`: Standalone interactive web application
- `railora.html`: Portable single-file bundle
- `backend/app.py`: Flask REST API with SQLite database
- `backend/requirements.txt`: Python package requirements
- `frontend/public/`: Vector and raster brand logo files
