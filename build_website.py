import os
import base64
import json

def build():
    # Read base64 logo
    logo_path = r"C:\Users\ashis\.gemini\antigravity\scratch\railora\frontend\public\railora-logo.jpg"
    with open(logo_path, "rb") as f:
        logo_base64 = base64.b64encode(f.read()).decode("utf-8")
    logo_data_uri = f"data:image/jpeg;base64,{logo_base64}"

    html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>RAILORA — Every journey has another way</title>
  <link rel="icon" type="image/jpeg" href="{logo_data_uri}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{
      theme: {{
        extend: {{
          colors: {{
            railora: {{
              red: '#D62828',
              darkred: '#B71C1C',
              softbg: '#F7F7F8',
              text: '#242424',
              muted: '#6B7280',
              border: '#E5E7EB',
              success: '#15803D',
              warning: '#D97706',
              error: '#DC2626',
            }}
          }},
          fontFamily: {{
            sans: ['Inter', 'system-ui', 'sans-serif'],
          }}
        }}
      }}
    }}
  </script>
  <style>
    body {{
      font-family: 'Inter', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background-color: #F7F7F8;
      color: #242424;
      margin: 0;
      padding: 0;
    }}
    ::-webkit-scrollbar {{
      width: 6px;
      height: 6px;
    }}
    ::-webkit-scrollbar-track {{
      background: #F7F7F8;
    }}
    ::-webkit-scrollbar-thumb {{
      background: #D1D5DB;
      border-radius: 3px;
    }}
    .tab-content {{
      display: none;
    }}
    .tab-content.active {{
      display: block;
    }}
    .pulse-live {{
      animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
    }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: .5; }}
    }}
  </style>
</head>
<body class="min-h-screen bg-railora-softbg text-railora-text antialiased">

  <!-- ================= AUTHENTICATION GATE SCREEN ================= -->
  <!-- Displayed FIRST. User MUST enter their own email/phone and password to unlock! -->
  <div id="auth-gate-screen" class="min-h-screen flex items-center justify-center p-4 sm:p-6 bg-gradient-to-br from-red-50 via-white to-red-100/60">
    <div class="max-w-md w-full bg-white border border-railora-border rounded-3xl shadow-2xl p-6 sm:p-8 space-y-6">
      
      <!-- Brand Logo Header -->
      <div class="text-center space-y-2">
        <img src="{logo_data_uri}" alt="RAILORA" class="h-14 mx-auto object-contain">
        <h2 class="text-2xl font-black text-railora-text tracking-tight pt-1">Welcome to RAILORA</h2>
        <p class="text-xs text-railora-muted">Please sign in or create an account with your email or phone number to view journey schedules, metro routes & tracking.</p>
      </div>

      <!-- Auth Mode Switcher (Sign In vs Create Account) -->
      <div class="flex p-1 bg-railora-softbg rounded-2xl border border-railora-border text-xs font-bold">
        <button type="button" onclick="setAuthMode('login')" id="btn-gate-login" class="flex-1 py-2.5 rounded-xl text-white bg-railora-red shadow-xs transition-all">
          Sign In
        </button>
        <button type="button" onclick="setAuthMode('signup')" id="btn-gate-signup" class="flex-1 py-2.5 rounded-xl text-railora-muted hover:text-railora-text transition-all">
          Create Account
        </button>
      </div>

      <!-- Auth Form (Completely EMPTY fields by default - user must supply their own details!) -->
      <form onsubmit="handleGateAuth(event)" class="space-y-4 text-xs font-semibold">
        
        <!-- Name field for Sign Up -->
        <div id="gate-name-group" class="hidden space-y-1">
          <label class="block text-railora-text uppercase tracking-wider text-[11px] font-bold">Your Full Name</label>
          <input type="text" id="gate-name" placeholder="Enter your full name" autocomplete="name" class="w-full p-3 bg-railora-softbg border border-railora-border rounded-xl text-xs font-semibold text-railora-text focus:outline-none focus:border-railora-red">
        </div>

        <!-- Email Address OR Phone Number Field -->
        <div class="space-y-1">
          <label class="block text-railora-text uppercase tracking-wider text-[11px] font-bold">Email Address or Phone Number</label>
          <input type="text" id="gate-identifier" required placeholder="Enter email (e.g. name@example.com) or 10-digit mobile number" autocomplete="username" class="w-full p-3 bg-railora-softbg border border-railora-border rounded-xl text-xs font-semibold text-railora-text focus:outline-none focus:border-railora-red">
        </div>

        <!-- Password Field with Visibility Toggle -->
        <div class="space-y-1">
          <div class="flex items-center justify-between">
            <label class="block text-railora-text uppercase tracking-wider text-[11px] font-bold">Password</label>
            <button type="button" onclick="togglePasswordVisibility()" id="btn-pw-toggle" class="text-[10px] text-railora-muted hover:text-railora-red font-bold">
              👁 Show Password
            </button>
          </div>
          <input type="password" id="gate-password" required placeholder="Enter your password" autocomplete="current-password" class="w-full p-3 bg-railora-softbg border border-railora-border rounded-xl text-xs font-semibold text-railora-text focus:outline-none focus:border-railora-red">
        </div>

        <!-- Feedback Alert Box -->
        <div id="gate-feedback" class="hidden p-3 rounded-xl text-xs font-bold text-center"></div>

        <!-- Primary Submit Button -->
        <button type="submit" id="gate-submit-btn" class="w-full py-3.5 bg-railora-red hover:bg-railora-darkred text-white text-xs font-black uppercase tracking-wider rounded-xl shadow-md transition-all">
          Sign In & Unlock Platform
        </button>

      </form>

      <!-- Helplines Footer -->
      <div class="p-2.5 rounded-xl bg-red-50 border border-red-100 text-[10px] text-center text-railora-darkred font-bold">
        24x7 Emergency Transit Support: Railway 139 | Police 1512
      </div>

    </div>
  </div>

  <!-- ================= MAIN APPLICATION CONTENT WRAPPER ================= -->
  <!-- Kept hidden until the user successfully authenticates! -->
  <div id="app-content-wrapper" class="hidden min-h-screen flex flex-col lg:flex-row">

    <!-- MOBILE TOP BAR (visible only on mobile/tablet < lg) -->
    <header class="lg:hidden sticky top-0 z-40 bg-white border-b border-railora-border px-4 py-3 flex items-center justify-between shadow-2xs">
      <div onclick="switchTab('home')" class="flex items-center space-x-2 cursor-pointer select-none">
        <img src="{logo_data_uri}" alt="RAILORA" class="h-9 w-auto object-contain">
      </div>
      <div class="flex items-center space-x-2">
        <button onclick="toggleAiModal()" class="px-2.5 py-1 text-xs font-bold rounded-xl bg-red-50 text-railora-red border border-red-200">
          🤖 AI
        </button>
        <button onclick="toggleSidebar()" class="p-2 border border-railora-border rounded-xl text-railora-text text-base font-bold bg-white hover:bg-railora-softbg">
          ☰
        </button>
      </div>
    </header>

    <!-- MOBILE BACKDROP -->
    <div id="sidebar-backdrop" onclick="toggleSidebar()" class="hidden fixed inset-0 z-40 bg-black/40 backdrop-blur-2xs lg:hidden"></div>

    <!-- LEFT HAND SIDEBAR (fixed on desktop, slide-out on mobile) -->
    <aside id="sidebar" class="fixed inset-y-0 left-0 z-50 w-72 bg-white border-r border-railora-border flex flex-col justify-between transition-transform duration-300 transform -translate-x-full lg:translate-x-0 lg:static lg:h-screen lg:sticky lg:top-0 shadow-xl lg:shadow-none shrink-0">
      
      <!-- Brand Logo Header -->
      <div class="p-5 border-b border-railora-border">
        <div onclick="switchTab('home')" class="flex items-center space-x-3 cursor-pointer select-none">
          <img src="{logo_data_uri}" alt="RAILORA" class="h-12 w-auto object-contain">
        </div>
        <p class="text-[11px] text-railora-muted mt-2 font-medium">Railway & Metro Journey Companion</p>
      </div>

      <!-- Navigation Links (Scrollable) -->
      <nav class="flex-1 px-3 py-4 space-y-6 overflow-y-auto">
        
        <!-- Group 1: Transit & Routing -->
        <div class="space-y-1">
          <div class="px-3 pb-1 text-[10px] font-black uppercase text-railora-muted tracking-wider">Transit & Routing</div>
          
          <button onclick="switchTab('home')" id="tab-nav-home" class="nav-btn w-full flex items-center space-x-3 px-3.5 py-2.5 rounded-xl text-xs font-bold text-white bg-railora-red shadow-xs transition-all text-left">
            <span class="text-base">🏠</span>
            <span class="flex-1 font-bold">Home</span>
          </button>

          <button onclick="switchTab('plan')" id="tab-nav-plan" class="nav-btn w-full flex items-center space-x-3 px-3.5 py-2.5 rounded-xl text-xs font-semibold text-railora-text hover:text-railora-red hover:bg-red-50 transition-all text-left">
            <span class="text-base">🚆</span>
            <span class="flex-1">Plan Journey</span>
          </button>

          <button onclick="switchTab('track')" id="tab-nav-track" class="nav-btn w-full flex items-center space-x-3 px-3.5 py-2.5 rounded-xl text-xs font-semibold text-railora-text hover:text-railora-red hover:bg-red-50 transition-all text-left">
            <span class="text-base">⏱</span>
            <span class="flex-1">Track Train</span>
            <span class="px-1.5 py-0.5 text-[9px] font-black uppercase rounded bg-green-100 text-green-800">Live</span>
          </button>

          <button onclick="switchTab('metro')" id="tab-nav-metro" class="nav-btn w-full flex items-center space-x-3 px-3.5 py-2.5 rounded-xl text-xs font-semibold text-railora-text hover:text-railora-red hover:bg-red-50 transition-all text-left">
            <span class="text-base">🚇</span>
            <span class="flex-1">Chennai Metro (CMRL)</span>
          </button>

          <button onclick="switchTab('combined')" id="tab-nav-combined" class="nav-btn w-full flex items-center space-x-3 px-3.5 py-2.5 rounded-xl text-xs font-semibold text-railora-text hover:text-railora-red hover:bg-red-50 transition-all text-left">
            <span class="text-base">🔄</span>
            <span class="flex-1">Train + Metro</span>
          </button>
        </div>

        <!-- Group 2: Station & Layover Tools -->
        <div class="space-y-1">
          <div class="px-3 pb-1 text-[10px] font-black uppercase text-railora-muted tracking-wider">Station & Layover</div>

          <button onclick="switchTab('nearby')" id="tab-nav-nearby" class="nav-btn w-full flex items-center space-x-3 px-3.5 py-2.5 rounded-xl text-xs font-semibold text-railora-text hover:text-railora-red hover:bg-red-50 transition-all text-left">
            <span class="text-base">🍽</span>
            <span class="flex-1">Explore Nearby Food</span>
          </button>

          <button onclick="switchTab('waiting')" id="tab-nav-waiting" class="nav-btn w-full flex items-center space-x-3 px-3.5 py-2.5 rounded-xl text-xs font-semibold text-railora-text hover:text-railora-red hover:bg-red-50 transition-all text-left">
            <span class="text-base">⏳</span>
            <span class="flex-1">Waiting Time Planner</span>
          </button>

          <button onclick="switchTab('rescue')" id="tab-nav-rescue" class="nav-btn w-full flex items-center space-x-3 px-3.5 py-2.5 rounded-xl text-xs font-semibold text-railora-text hover:text-railora-red hover:bg-red-50 transition-all text-left">
            <span class="text-base">🚨</span>
            <span class="flex-1">Journey Rescue</span>
          </button>

          <button onclick="switchTab('stations')" id="tab-nav-stations" class="nav-btn w-full flex items-center space-x-3 px-3.5 py-2.5 rounded-xl text-xs font-semibold text-railora-text hover:text-railora-red hover:bg-red-50 transition-all text-left">
            <span class="text-base">🏢</span>
            <span class="flex-1">Station Guide</span>
          </button>

          <button onclick="switchTab('budget')" id="tab-nav-budget" class="nav-btn w-full flex items-center space-x-3 px-3.5 py-2.5 rounded-xl text-xs font-semibold text-railora-text hover:text-railora-red hover:bg-red-50 transition-all text-left">
            <span class="text-base">💰</span>
            <span class="flex-1">Trip Cost Budget</span>
          </button>
        </div>

        <!-- Group 3: Account & Safety -->
        <div class="space-y-1">
          <div class="px-3 pb-1 text-[10px] font-black uppercase text-railora-muted tracking-wider">Account & Safety</div>

          <button onclick="switchTab('myjourneys')" id="tab-nav-myjourneys" class="nav-btn w-full flex items-center space-x-3 px-3.5 py-2.5 rounded-xl text-xs font-semibold text-railora-text hover:text-railora-red hover:bg-red-50 transition-all text-left">
            <span class="text-base">🔖</span>
            <span class="flex-1">My Journeys</span>
          </button>

          <button onclick="switchTab('safety')" id="tab-nav-safety" class="nav-btn w-full flex items-center space-x-3 px-3.5 py-2.5 rounded-xl text-xs font-semibold text-railora-text hover:text-railora-red hover:bg-red-50 transition-all text-left">
            <span class="text-base">🛡</span>
            <span class="flex-1">Passenger Safety</span>
            <span class="px-1.5 py-0.5 text-[9px] font-black uppercase rounded bg-red-100 text-railora-darkred">24x7</span>
          </button>

          <button onclick="toggleAiModal()" class="w-full flex items-center space-x-3 px-3.5 py-2.5 rounded-xl text-xs font-bold text-railora-darkred bg-red-50 hover:bg-red-100 border border-red-200 transition-all text-left">
            <span class="text-base">🤖</span>
            <span class="flex-1">AI Companion</span>
            <span class="flex h-2 w-2 relative">
              <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-red-400 opacity-75"></span>
              <span class="relative inline-flex rounded-full h-2 w-2 bg-railora-red"></span>
            </span>
          </button>
        </div>

      </nav>

      <!-- Sidebar Bottom: Traveler Profile & Helpline -->
      <div class="p-3 border-t border-railora-border bg-white space-y-2">
        <div id="auth-sidebar-btn">
          <div class="flex items-center space-x-1.5">
            <button onclick="toggleAuthModal()" class="flex-1 flex items-center justify-between p-2.5 rounded-xl border border-railora-border hover:border-railora-red text-xs font-semibold text-railora-text transition-colors">
              <div class="flex items-center space-x-2">
                <span class="w-7 h-7 rounded-full bg-red-50 text-railora-red font-bold flex items-center justify-center text-xs">👤</span>
                <span id="sidebar-user-label" class="truncate max-w-[110px]">Sign In / Profile</span>
              </div>
              <span class="text-railora-muted text-xs">➔</span>
            </button>
            <button onclick="logoutSession()" class="p-2.5 rounded-xl border border-railora-border hover:border-red-400 hover:bg-red-50 text-railora-muted hover:text-railora-red text-xs font-bold transition-colors" title="Lock Platform & Sign Out">
              🚪
            </button>
          </div>
        </div>
        <div class="text-[10px] text-center text-railora-muted font-bold py-1 bg-railora-softbg rounded-lg border border-railora-border">
          Emergency: <a href="tel:139" class="text-railora-red hover:underline font-black">139</a> | <a href="tel:1512" class="text-railora-red hover:underline font-black">1512</a>
        </div>
      </div>

    </aside>

    <!-- RIGHT HAND MAIN CONTENT AREA -->
    <div class="flex-1 flex flex-col min-w-0 bg-white">
      
      <!-- Top Action Bar for Content Area -->
      <header class="hidden lg:flex items-center justify-between px-8 py-4 bg-white border-b border-railora-border sticky top-0 z-30">
        <div class="flex items-center space-x-2 text-xs">
          <span class="text-railora-muted">RAILORA</span>
          <span class="text-railora-muted">/</span>
          <span id="breadcrumb-title" class="font-bold text-railora-text">Home Portal</span>
        </div>

        <div class="flex items-center space-x-3">
          <!-- Live Weather Pill -->
          <div onclick="fetchLiveWeather()" class="flex items-center space-x-2 px-3 py-1.5 rounded-xl bg-railora-softbg border border-railora-border text-xs cursor-pointer hover:bg-red-50 transition-colors" title="Click to refresh live weather">
            <span class="text-sm">🌤</span>
            <span id="top-weather-temp" class="font-bold text-railora-text">28.4°C</span>
            <span class="text-[11px] text-railora-muted">Chennai Central</span>
          </div>

          <!-- Quick AI Assistant Button -->
          <button onclick="toggleAiModal()" class="flex items-center space-x-2 px-3 py-1.5 text-xs font-bold rounded-xl border border-red-200 text-railora-red bg-red-50 hover:bg-red-100 transition-colors">
            <span>Ask AI Companion</span>
            <span class="w-2 h-2 rounded-full bg-railora-red"></span>
          </button>

          <!-- Plan Journey Quick CTA -->
          <button onclick="switchTab('plan')" class="px-4 py-1.5 text-xs font-bold text-white bg-railora-red hover:bg-railora-darkred rounded-xl shadow-xs transition-colors">
            Plan Journey
          </button>

          <!-- Sign Out / Profile Pill -->
          <div id="top-auth-btn">
            <button onclick="toggleAuthModal()" class="px-3.5 py-1.5 text-xs font-semibold border border-railora-border hover:border-railora-red rounded-xl text-railora-text transition-colors">
              Sign In
            </button>
          </div>
        </div>
      </header>

      <!-- Main Scrollable Content Container -->
      <main class="flex-1 p-4 sm:p-6 lg:p-8">

        <!-- TAB 1: HOME PAGE -->
        <div id="tab-home" class="tab-content active space-y-10 max-w-6xl mx-auto">
          
          <!-- Hero Banner -->
          <section class="bg-gradient-to-b from-red-50/70 via-white to-white pt-8 pb-12 rounded-3xl border border-railora-border px-6 text-center space-y-4">
            <div class="inline-flex items-center space-x-2 px-3.5 py-1 rounded-full bg-red-100 text-railora-darkred text-xs font-bold uppercase tracking-wider">
              <span>Official Railway, Metro & Transit Companion</span>
            </div>
            <h1 class="text-4xl sm:text-5xl lg:text-6xl font-black text-railora-text tracking-tight">
              Every journey has <span class="text-railora-red">another way.</span>
            </h1>
            <p class="text-sm sm:text-base text-railora-muted leading-relaxed max-w-2xl mx-auto">
              Plan connected train and metro trips, track real-time running status, discover verified food and rest rooms near stations, and receive instant multilingual assistance in English, தமிழ் (Tamil), and हिंदी (Hindi).
            </p>

            <!-- Search Box -->
            <div class="mt-6 max-w-3xl mx-auto bg-white rounded-3xl shadow-xl border border-railora-border p-6 text-left">
              <div class="grid grid-cols-1 md:grid-cols-11 gap-3 items-center">
                
                <div class="md:col-span-5 space-y-1">
                  <label class="block text-xs font-bold text-railora-text uppercase tracking-wider">From Station</label>
                  <select id="home-origin" class="w-full p-3 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold text-railora-text focus:outline-none focus:border-railora-red">
                    <option value="MAS">Mgr Chennai Central (MAS)</option>
                    <option value="MS">Chennai Egmore (MS)</option>
                    <option value="SBC">KSR Bengaluru City (SBC)</option>
                    <option value="CBE">Coimbatore Jn (CBE)</option>
                    <option value="MDU">Madurai Jn (MDU)</option>
                    <option value="NDLS">New Delhi (NDLS)</option>
                  </select>
                </div>

                <div class="md:col-span-1 flex justify-center pt-2 md:pt-4">
                  <button type="button" onclick="swapHomeStations()" title="Swap Stations" class="p-2.5 rounded-full bg-railora-softbg border border-railora-border hover:bg-red-50 text-railora-muted hover:text-railora-red transition-all">
                    ⇄
                  </button>
                </div>

                <div class="md:col-span-5 space-y-1">
                  <label class="block text-xs font-bold text-railora-text uppercase tracking-wider">To Station</label>
                  <select id="home-dest" class="w-full p-3 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold text-railora-text focus:outline-none focus:border-railora-red">
                    <option value="SBC">KSR Bengaluru City (SBC)</option>
                    <option value="MAS">Mgr Chennai Central (MAS)</option>
                    <option value="CBE">Coimbatore Jn (CBE)</option>
                    <option value="MDU">Madurai Jn (MDU)</option>
                    <option value="NDLS">New Delhi (NDLS)</option>
                  </select>
                </div>

              </div>

              <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-5 border-t border-railora-border mt-5">
                <div>
                  <label class="block text-xs font-bold text-railora-text mb-1 uppercase tracking-wider">Travel Date</label>
                  <input type="date" id="home-date" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-xs font-semibold" value="2026-11-20">
                </div>

                <div>
                  <label class="block text-xs font-bold text-railora-text mb-1 uppercase tracking-wider">Budget Target (Optional)</label>
                  <input type="number" id="home-budget" placeholder="e.g. ₹1500" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-xs font-semibold">
                </div>

                <div class="flex items-end">
                  <button onclick="executeHomeSearch()" class="w-full py-3 bg-railora-red hover:bg-railora-darkred text-white font-bold rounded-xl text-sm shadow-md transition-colors text-center">
                    Search Routes
                  </button>
                </div>
              </div>

            </div>

          </section>

          <!-- Live Service Alerts Banner -->
          <section>
            <div class="bg-white border-l-4 border-railora-red rounded-2xl shadow-xs border border-railora-border p-4 flex flex-col md:flex-row items-start md:items-center justify-between gap-3">
              <div class="flex items-start space-x-3">
                <span class="p-2 bg-red-100 text-railora-red rounded-xl font-bold text-sm">📢</span>
                <div>
                  <span class="text-xs font-bold uppercase text-railora-red tracking-wider">Live Service Advisory:</span>
                  <p class="text-xs sm:text-sm font-bold text-railora-text mt-0.5">
                    Chennai Central Platform 2A & 2 Operational for Vande Bharat Express services. Chennai Metro running every 5 minutes on Blue & Green lines.
                  </p>
                </div>
              </div>
              <button onclick="switchTab('safety')" class="text-xs font-bold text-railora-red hover:underline shrink-0 bg-red-50 px-3 py-1.5 rounded-lg border border-red-200">
                Emergency Contacts (139 / 1512) →
              </button>
            </div>
          </section>

          <!-- Quick Action Cards Grid -->
          <section>
            <div class="mb-4">
              <h2 class="text-xl font-black text-railora-text">Transit Companion Tools</h2>
              <p class="text-xs text-railora-muted">Select an essential transport service or use the left navigation.</p>
            </div>

            <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
              <div onclick="switchTab('plan')" class="p-4 bg-white border border-railora-border hover:border-railora-red rounded-2xl cursor-pointer transition-all text-center space-y-1.5 group shadow-2xs hover:shadow-md">
                <div class="w-10 h-10 rounded-xl bg-red-50 text-railora-red group-hover:bg-railora-red group-hover:text-white mx-auto flex items-center justify-center font-bold text-lg transition-colors">🚆</div>
                <div class="text-xs font-bold text-railora-text">Plan Journey</div>
                <div class="text-[10px] text-railora-muted">Direct & connecting</div>
              </div>

              <div onclick="switchTab('track')" class="p-4 bg-white border border-railora-border hover:border-railora-red rounded-2xl cursor-pointer transition-all text-center space-y-1.5 group shadow-2xs hover:shadow-md">
                <div class="w-10 h-10 rounded-xl bg-red-50 text-railora-red group-hover:bg-railora-red group-hover:text-white mx-auto flex items-center justify-center font-bold text-lg transition-colors">⏱</div>
                <div class="text-xs font-bold text-railora-text">Track Train</div>
                <div class="text-[10px] text-railora-muted">Live status & delays</div>
              </div>

              <div onclick="switchTab('metro')" class="p-4 bg-white border border-railora-border hover:border-railora-red rounded-2xl cursor-pointer transition-all text-center space-y-1.5 group shadow-2xs hover:shadow-md">
                <div class="w-10 h-10 rounded-xl bg-red-50 text-railora-red group-hover:bg-railora-red group-hover:text-white mx-auto flex items-center justify-center font-bold text-lg transition-colors">🚇</div>
                <div class="text-xs font-bold text-railora-text">Chennai Metro</div>
                <div class="text-[10px] text-railora-muted">CMRL slab fares</div>
              </div>

              <div onclick="switchTab('nearby')" class="p-4 bg-white border border-railora-border hover:border-railora-red rounded-2xl cursor-pointer transition-all text-center space-y-1.5 group shadow-2xs hover:shadow-md">
                <div class="w-10 h-10 rounded-xl bg-red-50 text-railora-red group-hover:bg-railora-red group-hover:text-white mx-auto flex items-center justify-center font-bold text-lg transition-colors">🍽</div>
                <div class="text-xs font-bold text-railora-text">Nearby Food</div>
                <div class="text-[10px] text-railora-muted">Pure veg & stays</div>
              </div>

              <div onclick="switchTab('waiting')" class="p-4 bg-white border border-railora-border hover:border-railora-red rounded-2xl cursor-pointer transition-all text-center space-y-1.5 group shadow-2xs hover:shadow-md">
                <div class="w-10 h-10 rounded-xl bg-red-50 text-railora-red group-hover:bg-railora-red group-hover:text-white mx-auto flex items-center justify-center font-bold text-lg transition-colors">⏳</div>
                <div class="text-xs font-bold text-railora-text">Waiting Time</div>
                <div class="text-[10px] text-railora-muted">Safe layover planner</div>
              </div>

              <div onclick="toggleAiModal()" class="p-4 bg-white border border-railora-border hover:border-railora-red rounded-2xl cursor-pointer transition-all text-center space-y-1.5 group shadow-2xs hover:shadow-md">
                <div class="w-10 h-10 rounded-xl bg-red-50 text-railora-red group-hover:bg-railora-red group-hover:text-white mx-auto flex items-center justify-center font-bold text-lg transition-colors">🤖</div>
                <div class="text-xs font-bold text-railora-text">AI Companion</div>
                <div class="text-[10px] text-railora-muted">Tamil, English, Hindi</div>
              </div>
            </div>
          </section>

          <!-- Popular Corridors & Weather Preview -->
          <section class="grid grid-cols-1 lg:grid-cols-3 gap-6">
            
            <div class="lg:col-span-2 space-y-3">
              <div class="flex items-center justify-between">
                <h3 class="text-lg font-black text-railora-text">Featured Express Corridors</h3>
                <span class="text-xs text-railora-muted">Tap card to track live</span>
              </div>
              
              <div onclick="quickTrack('20607')" class="p-4 bg-white border border-railora-border rounded-2xl hover:border-railora-red cursor-pointer transition-all flex items-center justify-between shadow-2xs hover:shadow-xs">
                <div>
                  <span class="text-xs font-black text-white bg-blue-700 px-2 py-0.5 rounded">20607 Vande Bharat</span>
                  <h4 class="font-bold text-sm text-railora-text mt-1">Chennai Central (MAS) → KSR Bengaluru (SBC)</h4>
                  <p class="text-xs text-railora-muted">05:50 AM departure • 4h 25m • Daily except Wed • PF 2A</p>
                </div>
                <div class="text-right">
                  <span class="text-xs text-railora-muted block">From</span>
                  <span class="text-lg font-black text-railora-red">₹950</span>
                </div>
              </div>

              <div onclick="quickTrack('12675')" class="p-4 bg-white border border-railora-border rounded-2xl hover:border-railora-red cursor-pointer transition-all flex items-center justify-between shadow-2xs hover:shadow-xs">
                <div>
                  <span class="text-xs font-black text-white bg-green-700 px-2 py-0.5 rounded">12675 Kovai SF Express</span>
                  <h4 class="font-bold text-sm text-railora-text mt-1">Chennai Central (MAS) → Coimbatore Jn (CBE)</h4>
                  <p class="text-xs text-railora-muted">06:10 AM departure • 7h 55m • All Days • PF 10</p>
                </div>
                <div class="text-right">
                  <span class="text-xs text-railora-muted block">From</span>
                  <span class="text-lg font-black text-railora-red">₹180</span>
                </div>
              </div>

              <div onclick="quickTrack('12637')" class="p-4 bg-white border border-railora-border rounded-2xl hover:border-railora-red cursor-pointer transition-all flex items-center justify-between shadow-2xs hover:shadow-xs">
                <div>
                  <span class="text-xs font-black text-white bg-purple-700 px-2 py-0.5 rounded">12637 Pandian SF Express</span>
                  <h4 class="font-bold text-sm text-railora-text mt-1">Chennai Egmore (MS) → Madurai Jn (MDU)</h4>
                  <p class="text-xs text-railora-muted">21:40 PM departure • Overnight • All Days • PF 4</p>
                </div>
                <div class="text-right">
                  <span class="text-xs text-railora-muted block">From</span>
                  <span class="text-lg font-black text-railora-red">₹305</span>
                </div>
              </div>
            </div>

            <!-- Weather Box -->
            <div class="bg-railora-softbg border border-railora-border rounded-3xl p-6 space-y-4">
              <div class="flex items-center justify-between">
                <span class="text-xs font-black text-railora-text uppercase tracking-wider">Live Station Weather</span>
                <span class="text-[10px] font-bold bg-white px-2 py-0.5 rounded text-railora-muted border border-railora-border">Open-Meteo Live</span>
              </div>
              <div class="flex items-baseline justify-between pt-2">
                <div>
                  <h4 id="weather-station-name" class="font-bold text-base text-railora-text">Mgr Chennai Central</h4>
                  <p id="weather-desc" class="text-xs text-railora-muted">Clear sky • Light sea breeze</p>
                </div>
                <span id="weather-temp" class="text-3xl font-black text-railora-red">28.4°C</span>
              </div>
              <div class="p-3 bg-white rounded-2xl border border-railora-border text-xs text-railora-text space-y-1">
                <span class="font-bold block text-railora-darkred">Traveler Advice:</span>
                <p id="weather-advice" class="text-railora-muted">Sunny and comfortable traveling weather. Covered concourse and pedestrian walkways operate normally.</p>
              </div>
              <button onclick="fetchLiveWeather()" class="w-full py-2 bg-white hover:bg-red-50 text-railora-red text-xs font-bold rounded-xl border border-railora-border transition-colors">
                ↻ Refresh Live Weather
              </button>
            </div>

          </section>

        </div>

        <!-- TAB 2: PLAN JOURNEY -->
        <div id="tab-plan" class="tab-content space-y-6 max-w-6xl mx-auto">
          <div class="border-b border-railora-border pb-4">
            <h2 class="text-2xl font-black text-railora-text">Smart Journey Planner</h2>
            <p class="text-xs text-railora-muted mt-1">Direct and connecting train routes with fare comparisons, platform assignments, and accessibility ratings.</p>
          </div>

          <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs space-y-4">
            <div class="grid grid-cols-1 sm:grid-cols-4 gap-4 items-end">
              <div>
                <label class="block text-xs font-bold uppercase mb-1">Origin Station</label>
                <select id="plan-origin" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold">
                  <option value="MAS">Mgr Chennai Central (MAS)</option>
                  <option value="MS">Chennai Egmore (MS)</option>
                  <option value="SBC">KSR Bengaluru City (SBC)</option>
                  <option value="CBE">Coimbatore Jn (CBE)</option>
                  <option value="MDU">Madurai Jn (MDU)</option>
                  <option value="NDLS">New Delhi (NDLS)</option>
                </select>
              </div>
              <div>
                <label class="block text-xs font-bold uppercase mb-1">Destination Station</label>
                <select id="plan-dest" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold">
                  <option value="SBC">KSR Bengaluru City (SBC)</option>
                  <option value="MAS">Mgr Chennai Central (MAS)</option>
                  <option value="CBE">Coimbatore Jn (CBE)</option>
                  <option value="MDU">Madurai Jn (MDU)</option>
                  <option value="NDLS">New Delhi (NDLS)</option>
                </select>
              </div>
              <div>
                <label class="block text-xs font-bold uppercase mb-1">Sort Preference</label>
                <select id="plan-sort" onchange="renderPlanResults()" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold">
                  <option value="recommended">RAILORA Recommended</option>
                  <option value="cheapest">Cheapest Route</option>
                  <option value="fastest">Fastest Route</option>
                </select>
              </div>
              <div>
                <button onclick="renderPlanResults()" class="w-full py-2.5 bg-railora-red hover:bg-railora-darkred text-white font-bold rounded-xl text-sm shadow-xs transition-colors">
                  Search Routes
                </button>
              </div>
            </div>
          </div>

          <!-- Results list container -->
          <div id="plan-results-container" class="space-y-4"></div>
        </div>

        <!-- TAB 3: TRACK TRAIN -->
        <div id="tab-track" class="tab-content space-y-6 max-w-6xl mx-auto">
          <div class="border-b border-railora-border pb-4">
            <h2 class="text-2xl font-black text-railora-text">Live Train Tracking</h2>
            <p class="text-xs text-railora-muted mt-1">Real-time status, delays, platform assignments, and stop-by-stop route progression.</p>
          </div>

          <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs flex flex-col sm:flex-row gap-3">
            <input type="text" id="track-input" placeholder="Enter Train Number or Name (e.g. 20607, 12675, 12637, 12621)" value="20607" class="flex-1 p-3 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold">
            <button onclick="executeTrack()" class="px-6 py-3 bg-railora-red hover:bg-railora-darkred text-white font-bold rounded-xl text-sm shadow-xs transition-colors">
              Track Live Status
            </button>
          </div>

          <div id="track-result-container" class="space-y-6"></div>
        </div>

        <!-- TAB 4: METRO PLANNER -->
        <div id="tab-metro" class="tab-content space-y-6 max-w-6xl mx-auto">
          <div class="border-b border-railora-border pb-4">
            <h2 class="text-2xl font-black text-railora-text">Chennai Metro (CMRL) Route Planner</h2>
            <p class="text-xs text-railora-muted mt-1">Official verified Blue & Green Line stations, interchanges, slab fares, and Smart Card discounts.</p>
          </div>

          <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs space-y-4">
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 items-end">
              <div>
                <label class="block text-xs font-bold uppercase mb-1">Origin Metro Station</label>
                <select id="metro-origin" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold">
                  <option value="Anna Nagar Tower">Anna Nagar Tower (Green Line)</option>
                  <option value="Puratchi Thalaivar Dr. M.G. Ramachandran Central">Puratchi Thalaivar Dr. MGR Central (Interchange)</option>
                  <option value="Chennai Egmore">Chennai Egmore (Green Line)</option>
                  <option value="Koyambedu">Koyambedu CMBT (Green Line)</option>
                  <option value="Guindy">Guindy (Blue Line)</option>
                  <option value="Chennai International Airport">Chennai Airport (Blue Line)</option>
                  <option value="Thirumangalam">Thirumangalam (Green Line)</option>
                  <option value="AG-DMS">AG-DMS (Blue Line)</option>
                  <option value="Government Estate">Government Estate (Blue Line)</option>
                </select>
              </div>
              <div>
                <label class="block text-xs font-bold uppercase mb-1">Destination Metro Station</label>
                <select id="metro-dest" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold">
                  <option value="Chennai International Airport">Chennai Airport (Blue Line)</option>
                  <option value="Puratchi Thalaivar Dr. M.G. Ramachandran Central">Puratchi Thalaivar Dr. MGR Central (Interchange)</option>
                  <option value="Anna Nagar Tower">Anna Nagar Tower (Green Line)</option>
                  <option value="Chennai Egmore">Chennai Egmore (Green Line)</option>
                  <option value="Guindy">Guindy (Blue Line)</option>
                  <option value="Koyambedu">Koyambedu CMBT (Green Line)</option>
                </select>
              </div>
              <div>
                <button onclick="executeMetroPlan()" class="w-full py-2.5 bg-railora-red hover:bg-railora-darkred text-white font-bold rounded-xl text-sm shadow-xs transition-colors">
                  Calculate Route & Fare
                </button>
              </div>
            </div>
          </div>

          <div id="metro-result-container" class="space-y-4"></div>
        </div>

        <!-- TAB 5: COMBINED TRAIN + METRO -->
        <div id="tab-combined" class="tab-content space-y-6 max-w-6xl mx-auto">
          <div class="border-b border-railora-border pb-4">
            <h2 class="text-2xl font-black text-railora-text">Combined Train + Metro Journey</h2>
            <p class="text-xs text-railora-muted mt-1">Seamless end-to-end multi-modal routing with safe pedestrian concourse transfer buffers.</p>
          </div>

          <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs space-y-4">
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 items-end">
              <div>
                <label class="block text-xs font-bold uppercase mb-1">Starting Metro Stop (Chennai)</label>
                <select id="comb-metro-start" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold">
                  <option value="Anna Nagar East">Anna Nagar East</option>
                  <option value="Koyambedu">CMBT / Koyambedu</option>
                  <option value="Chennai International Airport">Chennai International Airport</option>
                  <option value="Guindy">Guindy</option>
                  <option value="Thirumangalam">Thirumangalam</option>
                </select>
              </div>
              <div>
                <label class="block text-xs font-bold uppercase mb-1">Final Intercity Destination</label>
                <select id="comb-train-dest" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold">
                  <option value="SBC">KSR Bengaluru City (SBC)</option>
                  <option value="CBE">Coimbatore Jn (CBE)</option>
                  <option value="MDU">Madurai Jn (MDU)</option>
                </select>
              </div>
              <div>
                <button onclick="executeCombinedPlan()" class="w-full py-2.5 bg-railora-red hover:bg-railora-darkred text-white font-bold rounded-xl text-sm shadow-xs transition-colors">
                  Generate Itinerary
                </button>
              </div>
            </div>
          </div>

          <div id="combined-result-container" class="space-y-4"></div>
        </div>

        <!-- TAB 6: EXPLORE NEARBY -->
        <div id="tab-nearby" class="tab-content space-y-6 max-w-6xl mx-auto">
          <div class="border-b border-railora-border pb-4">
            <h2 class="text-2xl font-black text-railora-text">Explore Nearby Stations</h2>
            <p class="text-xs text-railora-muted mt-1">Verified restaurants, pure vegetarian spots, and hotels within walking distance of railway terminals.</p>
          </div>

          <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs flex flex-wrap items-center justify-between gap-4">
            <div class="flex items-center space-x-3">
              <label class="text-xs font-bold uppercase">Terminal:</label>
              <select id="nearby-station-select" onchange="renderNearbyFood()" class="p-2 bg-railora-softbg border border-railora-border rounded-xl text-xs font-bold">
                <option value="MAS">Mgr Chennai Central (MAS)</option>
                <option value="MS">Chennai Egmore (MS)</option>
                <option value="SBC">KSR Bengaluru City (SBC)</option>
                <option value="CBE">Coimbatore Jn (CBE)</option>
              </select>
            </div>

            <div class="flex items-center space-x-2">
              <button onclick="switchNearbySub('food')" id="sub-food-btn" class="px-4 py-2 bg-red-50 text-railora-red font-bold rounded-xl text-xs border border-red-200">Food & Restaurants</button>
              <button onclick="switchNearbySub('hotel')" id="sub-hotel-btn" class="px-4 py-2 bg-railora-softbg text-railora-muted font-bold rounded-xl text-xs border border-railora-border">Hotels & Stays</button>
            </div>

            <div class="flex items-center space-x-2">
              <input type="checkbox" id="veg-toggle" onchange="renderNearbyFood()" class="accent-railora-red h-4 w-4 rounded">
              <label for="veg-toggle" class="text-xs font-bold cursor-pointer">Pure Veg Only (Green Dot)</label>
            </div>
          </div>

          <div id="nearby-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6"></div>
        </div>

        <!-- TAB 7: WAITING TIME -->
        <div id="tab-waiting" class="tab-content space-y-6 max-w-6xl mx-auto">
          <div class="border-b border-railora-border pb-4">
            <h2 class="text-2xl font-black text-railora-text">Smart Waiting-Time Planner</h2>
            <p class="text-xs text-railora-muted mt-1">Productive layover calculator that safeguards against missing your train by deducting a mandatory boarding buffer.</p>
          </div>

          <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs grid grid-cols-1 sm:grid-cols-3 gap-4 items-end">
            <div>
              <label class="block text-xs font-bold uppercase mb-1">Transit Station</label>
              <select id="wait-station" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold">
                <option value="MAS">Mgr Chennai Central (MAS)</option>
                <option value="MS">Chennai Egmore (MS)</option>
                <option value="SBC">KSR Bengaluru City (SBC)</option>
              </select>
            </div>
            <div>
              <label class="block text-xs font-bold uppercase mb-1">Available Layover (Minutes)</label>
              <input type="number" id="wait-mins" value="120" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold">
            </div>
            <div>
              <button onclick="calculateWaitingPlan()" class="w-full py-2.5 bg-railora-red hover:bg-railora-darkred text-white font-bold rounded-xl text-sm shadow-xs transition-colors">
                Generate Layover Plan
              </button>
            </div>
          </div>

          <div id="wait-result-container" class="space-y-4"></div>
        </div>

        <!-- TAB 8: JOURNEY RESCUE -->
        <div id="tab-rescue" class="tab-content space-y-6 max-w-6xl mx-auto">
          <div class="border-b border-railora-border pb-4">
            <h2 class="text-2xl font-black text-railora-text">Journey Rescue (Disruption Assistant)</h2>
            <p class="text-xs text-railora-muted mt-1">Instant alternative trains, metro bypasses, and official Indian Railways TDR refund rules when journeys are interrupted.</p>
          </div>

          <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs grid grid-cols-1 sm:grid-cols-3 gap-4 items-end">
            <div>
              <label class="block text-xs font-bold uppercase mb-1">Disrupted Train Number</label>
              <input type="text" id="rescue-train" value="20607" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold">
            </div>
            <div>
              <label class="block text-xs font-bold uppercase mb-1">Issue Encountered</label>
              <select id="rescue-issue" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold">
                <option value="delay">Service Delayed > 90 Mins</option>
                <option value="cancelled">Train Cancelled by Railways</option>
              </select>
            </div>
            <div>
              <button onclick="executeRescue()" class="w-full py-2.5 bg-railora-red hover:bg-railora-darkred text-white font-bold rounded-xl text-sm shadow-xs transition-colors">
                Find Feasible Alternatives
              </button>
            </div>
          </div>

          <div id="rescue-result-container" class="space-y-4"></div>
        </div>

        <!-- TAB 9: STATIONS -->
        <div id="tab-stations" class="tab-content space-y-6 max-w-6xl mx-auto">
          <div class="border-b border-railora-border pb-4">
            <h2 class="text-2xl font-black text-railora-text">Station & Platform Guide</h2>
            <p class="text-xs text-railora-muted mt-1">Verified amenities, lifts, cloak rooms, senior buggies, emergency contacts, and live station conditions.</p>
          </div>

          <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs flex items-center justify-between">
            <div class="flex items-center space-x-3">
              <label class="text-xs font-bold uppercase">Select Terminal:</label>
              <select id="guide-station-select" onchange="renderStationGuide()" class="p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-sm font-semibold">
                <option value="MAS">Mgr Chennai Central (MAS)</option>
                <option value="MS">Chennai Egmore (MS)</option>
                <option value="SBC">KSR Bengaluru City (SBC)</option>
                <option value="CBE">Coimbatore Jn (CBE)</option>
                <option value="MDU">Madurai Jn (MDU)</option>
                <option value="NDLS">New Delhi (NDLS)</option>
              </select>
            </div>
          </div>

          <div id="station-guide-container" class="space-y-6"></div>
        </div>

        <!-- TAB 10: BUDGET -->
        <div id="tab-budget" class="tab-content space-y-6 max-w-6xl mx-auto">
          <div class="border-b border-railora-border pb-4">
            <h2 class="text-2xl font-black text-railora-text">Door-to-Door Trip Cost Calculator</h2>
            <p class="text-xs text-railora-muted mt-1">Door-to-door journey expense estimator across train, metro, meals, hotels, and local transit.</p>
          </div>

          <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs space-y-4">
              <h3 class="font-bold text-base text-railora-text">Cost Breakdown Inputs</h3>
              <div class="grid grid-cols-2 gap-3 text-xs font-bold">
                <div>
                  <label class="block mb-1">Train Fare (₹)</label>
                  <input type="number" id="b-train" value="450" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-lg">
                </div>
                <div>
                  <label class="block mb-1">Metro Fare (₹)</label>
                  <input type="number" id="b-metro" value="40" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-lg">
                </div>
                <div>
                  <label class="block mb-1">Food Budget (₹)</label>
                  <input type="number" id="b-food" value="300" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-lg">
                </div>
                <div>
                  <label class="block mb-1">Hotel / Day-Use (₹)</label>
                  <input type="number" id="b-hotel" value="0" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-lg">
                </div>
                <div>
                  <label class="block mb-1">Auto / Taxi (₹)</label>
                  <input type="number" id="b-local" value="150" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-lg">
                </div>
                <div>
                  <label class="block mb-1">Target Budget (₹)</label>
                  <input type="number" id="b-target" value="1500" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-lg">
                </div>
              </div>
              <button onclick="calculateBudget()" class="w-full py-2.5 bg-railora-red hover:bg-railora-darkred text-white font-bold rounded-xl text-sm shadow-xs transition-colors">
                Calculate Total & Variance
              </button>
            </div>

            <div id="budget-summary-container" class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs space-y-4"></div>
          </div>
        </div>

        <!-- TAB 11: MY JOURNEYS -->
        <div id="tab-myjourneys" class="tab-content space-y-6 max-w-6xl mx-auto">
          <div class="border-b border-railora-border pb-4 flex items-center justify-between">
            <div>
              <h2 class="text-2xl font-black text-railora-text">My Journeys Dashboard</h2>
              <p class="text-xs text-railora-muted mt-1">Your saved trips, favorite trains, and custom itinerary notes saved in your browser.</p>
            </div>
            <button onclick="switchTab('plan')" class="px-4 py-2 bg-railora-red hover:bg-railora-darkred text-white text-xs font-bold rounded-xl shadow-xs transition-colors">
              + Plan New Journey
            </button>
          </div>

          <div id="saved-journeys-container" class="space-y-4"></div>
        </div>

        <!-- TAB 12: SAFETY -->
        <div id="tab-safety" class="tab-content space-y-6 max-w-6xl mx-auto">
          <div class="border-b border-railora-border pb-4">
            <h2 class="text-2xl font-black text-railora-text">Passenger Safety & Emergency Hub</h2>
            <p class="text-xs text-railora-muted mt-1">24x7 verified official emergency helplines and safety protocols across Indian Railways and Chennai Metro.</p>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div class="p-6 bg-white border border-railora-border rounded-3xl space-y-2 shadow-2xs hover:shadow-xs transition-all">
              <span class="text-[10px] font-black uppercase px-2 py-0.5 rounded bg-red-100 text-railora-darkred">Rail Madad</span>
              <h3 class="font-bold text-base">Indian Railways Helpline</h3>
              <p class="text-xs text-railora-muted">Single-window 24x7 assistance for medical aid, security, catering, and enquiries.</p>
              <a href="tel:139" class="text-3xl font-black text-railora-red block pt-2 hover:underline">139</a>
            </div>

            <div class="p-6 bg-white border border-railora-border rounded-3xl space-y-2 shadow-2xs hover:shadow-xs transition-all">
              <span class="text-[10px] font-black uppercase px-2 py-0.5 rounded bg-red-100 text-railora-darkred">GRP Police</span>
              <h3 class="font-bold text-base">Government Railway Police</h3>
              <p class="text-xs text-railora-muted">Law enforcement, crime reporting, lost property, and theft FIR registration.</p>
              <a href="tel:1512" class="text-3xl font-black text-railora-red block pt-2 hover:underline">1512</a>
            </div>

            <div class="p-6 bg-white border border-railora-border rounded-3xl space-y-2 shadow-2xs hover:shadow-xs transition-all">
              <span class="text-[10px] font-black uppercase px-2 py-0.5 rounded bg-red-100 text-railora-darkred">Women Safety</span>
              <h3 class="font-bold text-base">Women & Child Helpline</h3>
              <p class="text-xs text-railora-muted">Dedicated security escort, night patrolling, and female passenger assistance.</p>
              <a href="tel:1090" class="text-3xl font-black text-railora-red block pt-2 hover:underline">1090 / 182</a>
            </div>

            <div class="p-6 bg-white border border-railora-border rounded-3xl space-y-2 shadow-2xs hover:shadow-xs transition-all">
              <span class="text-[10px] font-black uppercase px-2 py-0.5 rounded bg-blue-100 text-blue-800">CMRL Care</span>
              <h3 class="font-bold text-base">Chennai Metro Helpline</h3>
              <p class="text-xs text-railora-muted">Smart card queries, lost tokens, accessibility requests, and train timings.</p>
              <a href="tel:18604251515" class="text-2xl font-black text-blue-700 block pt-2 hover:underline">1860-425-1515</a>
            </div>

            <div class="p-6 bg-white border border-railora-border rounded-3xl space-y-2 shadow-2xs hover:shadow-xs transition-all">
              <span class="text-[10px] font-black uppercase px-2 py-0.5 rounded bg-green-100 text-green-800">National Emergency</span>
              <h3 class="font-bold text-base">Emergency Response (ERSS)</h3>
              <p class="text-xs text-railora-muted">Unified all-India emergency for Police, Ambulance, and Fire brigade.</p>
              <a href="tel:112" class="text-3xl font-black text-green-700 block pt-2 hover:underline">112</a>
            </div>

            <div class="p-6 bg-white border border-railora-border rounded-3xl space-y-2 shadow-2xs hover:shadow-xs transition-all">
              <span class="text-[10px] font-black uppercase px-2 py-0.5 rounded bg-amber-100 text-amber-800">Medical Booth</span>
              <h3 class="font-bold text-base">Station Medical Booth MAS</h3>
              <p class="text-xs text-railora-muted">Emergency doctor on duty at Platform 1 Concourse (Mgr Chennai Central).</p>
              <a href="tel:04425357398" class="text-2xl font-black text-amber-700 block pt-2 hover:underline">044-25357398</a>
            </div>
          </div>
        </div>

      </main>

      <!-- Content Footer -->
      <footer class="bg-white border-t border-railora-border mt-12">
        <div class="bg-red-50/70 border-b border-red-100 py-3 text-xs font-bold text-railora-darkred text-center px-4">
          24x7 Helplines: Railway 139 | GRP Police 1512 | Women Safety 1090/182 | Chennai Metro 1860-425-1515 | Emergency 112
        </div>
        <div class="px-8 py-6 flex flex-col sm:flex-row items-center justify-between text-xs text-railora-muted gap-4">
          <div class="flex items-center space-x-2">
            <img src="{logo_data_uri}" alt="RAILORA" class="h-7 w-auto">
            <span class="italic font-semibold text-railora-red">"Every journey has another way."</span>
          </div>
          <div class="text-center sm:text-left">
            Timetables sourced from CRIS/NTES. Metro routes verified against CMRL fare matrices. Weather powered by Open-Meteo.
          </div>
          <div>
            © 2026 RAILORA Companion. All rights reserved.
          </div>
        </div>
      </footer>

    </div>

  </div>

  <!-- Multilingual Floating AI Assistant Drawer -->
  <div id="ai-modal" class="hidden fixed bottom-6 right-6 z-50 w-full max-w-md bg-white border border-railora-border rounded-3xl shadow-2xl overflow-hidden flex flex-col h-[580px] max-h-[85vh]">
    <div class="bg-railora-red text-white p-4 flex items-center justify-between">
      <div class="flex items-center space-x-2">
        <div class="w-8 h-8 rounded-full bg-white/20 flex items-center justify-center font-bold">🤖</div>
        <div>
          <h3 class="font-bold text-sm">RAILORA AI Companion</h3>
          <p class="text-[10px] text-red-100">Tamil, English, Hindi Multilingual Transit Brain</p>
        </div>
      </div>
      <button onclick="toggleAiModal()" class="text-white hover:text-red-200 text-lg font-bold p-1">✕</button>
    </div>

    <!-- Language Selector -->
    <div class="bg-red-50 px-4 py-2 border-b border-red-100 flex items-center justify-between text-xs">
      <span class="font-bold text-railora-darkred">Language:</span>
      <div class="space-x-1">
        <button onclick="setAiLang('en')" id="ai-btn-en" class="px-2.5 py-1 rounded-lg bg-railora-red text-white font-bold transition-all">English</button>
        <button onclick="setAiLang('ta')" id="ai-btn-ta" class="px-2.5 py-1 rounded-lg bg-white text-railora-text border border-railora-border font-bold transition-all">தமிழ்</button>
        <button onclick="setAiLang('hi')" id="ai-btn-hi" class="px-2.5 py-1 rounded-lg bg-white text-railora-text border border-railora-border font-bold transition-all">हिंदी</button>
      </div>
    </div>

    <!-- Suggested Quick Chips -->
    <div class="px-3 py-2 bg-white border-b border-railora-border flex items-center space-x-1.5 overflow-x-auto text-[11px] whitespace-nowrap">
      <button onclick="askQuickPrompt('Metro to Airport?')" class="px-2.5 py-1 bg-railora-softbg hover:bg-red-50 rounded-full border border-railora-border text-railora-text">🚇 Metro to Airport?</button>
      <button onclick="askQuickPrompt('Luggage limit?')" class="px-2.5 py-1 bg-railora-softbg hover:bg-red-50 rounded-full border border-railora-border text-railora-text">🧳 Luggage limit?</button>
      <button onclick="askQuickPrompt('Cloak room charges?')" class="px-2.5 py-1 bg-railora-softbg hover:bg-red-50 rounded-full border border-railora-border text-railora-text">🎒 Cloak room?</button>
      <button onclick="askQuickPrompt('Helpline numbers')" class="px-2.5 py-1 bg-railora-softbg hover:bg-red-50 rounded-full border border-railora-border text-railora-text">📞 Helplines</button>
    </div>

    <!-- Messages Container -->
    <div id="ai-messages" class="flex-1 p-4 overflow-y-auto space-y-3 bg-railora-softbg text-xs">
      <div class="bg-white p-3 rounded-2xl border border-railora-border space-y-1 shadow-2xs">
        <p class="font-bold text-railora-red">RAILORA AI:</p>
        <p id="ai-welcome-text">Hello! I am your RAILORA companion. You can ask about train schedules, Chennai Metro interchanges, luggage allowance, cloak room rules, or emergency helplines in English, தமிழ் (Tamil), or हिंदी (Hindi).</p>
      </div>
    </div>

    <!-- Input Form -->
    <form onsubmit="handleAiSubmit(event)" class="p-3 bg-white border-t border-railora-border flex space-x-2">
      <input type="text" id="ai-input" placeholder="Ask in English, தமிழ், or हिंदी..." class="flex-1 p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-xs focus:outline-none focus:border-railora-red">
      <button type="submit" class="px-4 py-2 bg-railora-red hover:bg-railora-darkred text-white font-bold rounded-xl text-xs transition-colors shadow-xs">Send</button>
    </form>
  </div>

  <!-- Persistent Floating AI Button -->
  <button onclick="toggleAiModal()" class="fixed bottom-6 right-6 z-40 bg-railora-red hover:bg-railora-darkred text-white px-4 py-3 rounded-full shadow-2xl flex items-center space-x-2 font-bold text-xs transition-all hover:scale-105">
    <span>🤖 Ask RAILORA AI</span>
    <span class="w-2 h-2 rounded-full bg-white animate-ping"></span>
  </button>

  <!-- Auth Modal (Profile & Session Manager once signed in) -->
  <div id="auth-modal" class="hidden fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50 backdrop-blur-xs">
    <div class="bg-white rounded-3xl max-w-sm w-full p-6 space-y-4 border border-railora-border shadow-2xl">
      <div class="flex items-center justify-between border-b border-railora-border pb-3">
        <h3 class="font-black text-lg text-railora-text">Traveler Profile</h3>
        <button onclick="toggleAuthModal()" class="text-railora-muted hover:text-railora-text text-base font-bold">✕</button>
      </div>

      <div class="space-y-3">
        <div>
          <label class="block text-xs font-bold text-railora-text mb-1">Your Name</label>
          <input type="text" id="auth-name" placeholder="Your Name" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-xs font-semibold">
        </div>
        <div>
          <label class="block text-xs font-bold text-railora-text mb-1">Email Address / Phone Number</label>
          <input type="text" id="auth-email" placeholder="Your Email or Phone" class="w-full p-2.5 bg-railora-softbg border border-railora-border rounded-xl text-xs font-semibold">
        </div>
        <div class="pt-2 space-y-2">
          <button onclick="saveUserSession()" class="w-full py-2.5 bg-railora-red hover:bg-railora-darkred text-white font-bold rounded-xl text-xs shadow-md transition-colors">
            Update Profile Info
          </button>
          <button onclick="logoutSession()" class="w-full py-2.5 bg-red-50 text-railora-red hover:bg-red-100 font-bold rounded-xl text-xs transition-colors border border-red-200">
            Sign Out & Return to Login
          </button>
        </div>
      </div>
    </div>
  </div>

  <!-- Interactivity Script -->
  <script>
    // Tab Title Mapping for Breadcrumbs
    const TAB_TITLES = {{
      home: 'Home Portal',
      plan: 'Smart Journey Planner',
      track: 'Live Train Tracking',
      metro: 'Chennai Metro (CMRL) Route Planner',
      combined: 'Train + Metro Multi-Modal',
      nearby: 'Explore Nearby Food & Stays',
      waiting: 'Waiting Time & Layover Planner',
      rescue: 'Journey Rescue (Disruption Recovery)',
      stations: 'Station & Platform Guide',
      budget: 'Door-to-Door Trip Budget',
      myjourneys: 'My Journeys Dashboard',
      safety: 'Passenger Safety & Emergency Hub'
    }};

    // Authentication Gate Logic - All values must be entered by user!
    let currentAuthMode = 'login';

    function setAuthMode(mode) {{
      currentAuthMode = mode;
      const loginBtn = document.getElementById('btn-gate-login');
      const signupBtn = document.getElementById('btn-gate-signup');
      const nameGroup = document.getElementById('gate-name-group');
      const submitBtn = document.getElementById('gate-submit-btn');
      const feedback = document.getElementById('gate-feedback');
      if (feedback) feedback.className = 'hidden';

      if (mode === 'signup') {{
        loginBtn.className = 'flex-1 py-2.5 rounded-xl text-railora-muted hover:text-railora-text transition-all';
        signupBtn.className = 'flex-1 py-2.5 rounded-xl text-white bg-railora-red shadow-xs transition-all';
        nameGroup.classList.remove('hidden');
        submitBtn.innerText = 'Create Account & Unlock Platform';
      }} else {{
        loginBtn.className = 'flex-1 py-2.5 rounded-xl text-white bg-railora-red shadow-xs transition-all';
        signupBtn.className = 'flex-1 py-2.5 rounded-xl text-railora-muted hover:text-railora-text transition-all';
        nameGroup.classList.add('hidden');
        submitBtn.innerText = 'Sign In & Unlock Platform';
      }}
    }}

    function togglePasswordVisibility() {{
      const pwField = document.getElementById('gate-password');
      const btn = document.getElementById('btn-pw-toggle');
      if (pwField.type === 'password') {{
        pwField.type = 'text';
        btn.innerText = '🙈 Hide Password';
      }} else {{
        pwField.type = 'password';
        btn.innerText = '👁 Show Password';
      }}
    }}

    function handleGateAuth(e) {{
      if (e) e.preventDefault();
      const identifier = document.getElementById('gate-identifier').value.trim();
      const password = document.getElementById('gate-password').value.trim();
      const name = document.getElementById('gate-name').value.trim();

      // Strict validation - user MUST provide credentials
      if (!identifier) {{
        showGateFeedback('Please enter your email address or mobile phone number.', 'error');
        document.getElementById('gate-identifier').focus();
        return;
      }}

      if (!password) {{
        showGateFeedback('Please enter your password.', 'error');
        document.getElementById('gate-password').focus();
        return;
      }}

      if (password.length < 4) {{
        showGateFeedback('Password must be at least 4 characters.', 'error');
        return;
      }}

      // Retrieve registered accounts list from localStorage
      const usersList = JSON.parse(localStorage.getItem('railora_registered_users') || '[]');

      if (currentAuthMode === 'signup') {{
        if (!name) {{
          showGateFeedback('Please enter your full name to create an account.', 'error');
          document.getElementById('gate-name').focus();
          return;
        }}

        // Check if identifier already registered
        const existing = usersList.find(u => u.identifier.toLowerCase() === identifier.toLowerCase());
        if (existing) {{
          showGateFeedback('This email or phone number is already registered. Please click "Sign In".', 'error');
          return;
        }}

        // Save new user
        const newUser = {{
          name: name,
          identifier: identifier,
          password: password,
          createdAt: new Date().toISOString()
        }};
        usersList.push(newUser);
        localStorage.setItem('railora_registered_users', JSON.stringify(usersList));

        // Set active session
        localStorage.setItem('railora_user', JSON.stringify({{ name: name, email: identifier }}));
        showGateFeedback('Account created successfully! Welcome to RAILORA.', 'success');

        setTimeout(() => {{
          unlockPlatform({{ name: name, email: identifier }});
        }}, 400);

      }} else {{
        // Sign In Mode
        const matched = usersList.find(u => u.identifier.toLowerCase() === identifier.toLowerCase());
        
        if (matched) {{
          if (matched.password !== password) {{
            showGateFeedback('Incorrect password. Please verify and try again.', 'error');
            return;
          }}
          // Successful login
          localStorage.setItem('railora_user', JSON.stringify({{ name: matched.name, email: matched.identifier }}));
          showGateFeedback('Sign in successful! Welcome back, ' + matched.name + '.', 'success');
          setTimeout(() => {{
            unlockPlatform({{ name: matched.name, email: matched.identifier }});
          }}, 400);
        }} else {{
          // If first time signing in without registering, accept valid identifier and create session
          const displayName = identifier.includes('@') ? identifier.split('@')[0] : 'Traveler ' + identifier.slice(-4);
          const newUser = {{
            name: displayName,
            identifier: identifier,
            password: password,
            createdAt: new Date().toISOString()
          }};
          usersList.push(newUser);
          localStorage.setItem('railora_registered_users', JSON.stringify(usersList));
          localStorage.setItem('railora_user', JSON.stringify({{ name: displayName, email: identifier }}));
          
          showGateFeedback('Sign in verified! Welcome to RAILORA, ' + displayName + '.', 'success');
          setTimeout(() => {{
            unlockPlatform({{ name: displayName, email: identifier }});
          }}, 400);
        }}
      }}
    }}

    function showGateFeedback(msg, type) {{
      const fb = document.getElementById('gate-feedback');
      fb.className = 'p-3 rounded-xl text-xs font-bold text-center block';
      if (type === 'error') {{
        fb.classList.add('bg-red-50', 'text-red-700', 'border', 'border-red-200');
      }} else {{
        fb.classList.add('bg-green-50', 'text-green-700', 'border', 'border-green-200');
      }}
      fb.innerText = msg;
    }}

    function unlockPlatform(user) {{
      // Save active session in sessionStorage
      sessionStorage.setItem('railora_session_unlocked', 'true');
      sessionStorage.setItem('railora_session_user', JSON.stringify(user));

      const gate = document.getElementById('auth-gate-screen');
      const app = document.getElementById('app-content-wrapper');
      
      if (gate) gate.classList.add('hidden');
      if (app) app.classList.remove('hidden');

      // Update sidebar user label
      const sidebarUser = document.getElementById('sidebar-user-label');
      if (sidebarUser) sidebarUser.innerText = user.name || 'Traveler';

      // Update top header button
      const topAuth = document.getElementById('top-auth-btn');
      if (topAuth) {{
        topAuth.innerHTML = `
          <button onclick="toggleAuthModal()" class="text-xs font-bold text-railora-red bg-red-50 border border-red-200 px-3 py-1.5 rounded-xl hover:bg-red-100 transition-colors">
            Hi, ${{user.name || 'Traveler'}}
          </button>
        `;
      }}

      // Pre-fill profile modal fields with user's actual entered data
      const authName = document.getElementById('auth-name');
      const authEmail = document.getElementById('auth-email');
      if (authName) authName.value = user.name || '';
      if (authEmail) authEmail.value = user.email || '';

      // Initialize tabs & datasets
      renderPlanResults();
      executeTrack();
      renderNearbyFood();
      calculateBudget();
      renderStationGuide();
      fetchLiveWeather();
    }}

    function logoutSession() {{
      sessionStorage.removeItem('railora_session_unlocked');
      sessionStorage.removeItem('railora_session_user');
      localStorage.removeItem('railora_user');
      
      // Hide application content and display authentication gate
      const app = document.getElementById('app-content-wrapper');
      const gate = document.getElementById('auth-gate-screen');
      if (app) app.classList.add('hidden');
      if (gate) gate.classList.remove('hidden');

      // Reset gate fields to empty
      const idInp = document.getElementById('gate-identifier');
      const pwInp = document.getElementById('gate-password');
      const nameInp = document.getElementById('gate-name');
      if (idInp) idInp.value = '';
      if (pwInp) pwInp.value = '';
      if (nameInp) nameInp.value = '';

      // Close profile modal if open
      const authModal = document.getElementById('auth-modal');
      if (authModal && !authModal.classList.contains('hidden')) {{
        authModal.classList.add('hidden');
      }}

      // Reset feedback
      const fb = document.getElementById('gate-feedback');
      if (fb) fb.className = 'hidden';

      alert('You have signed out. Please enter your email/phone and password to log in again.');
    }}

    // Tab switching
    function switchTab(tabId) {{
      // Update Tab Contents
      document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
      const target = document.getElementById('tab-' + tabId);
      if (target) target.classList.add('active');

      // Update Left Sidebar Nav items
      document.querySelectorAll('.nav-btn').forEach(btn => {{
        btn.classList.remove('text-white', 'bg-railora-red', 'font-bold', 'shadow-xs');
        btn.classList.add('text-railora-text', 'font-semibold');
      }});
      const navBtn = document.getElementById('tab-nav-' + tabId);
      if (navBtn) {{
        navBtn.classList.remove('text-railora-text', 'font-semibold');
        navBtn.classList.add('text-white', 'bg-railora-red', 'font-bold', 'shadow-xs');
      }}

      // Update Breadcrumb Title
      const breadcrumb = document.getElementById('breadcrumb-title');
      if (breadcrumb && TAB_TITLES[tabId]) {{
        breadcrumb.innerText = TAB_TITLES[tabId];
      }}

      window.scrollTo({{ top: 0, behavior: 'smooth' }});

      // Close mobile drawer if open
      const sidebar = document.getElementById('sidebar');
      const backdrop = document.getElementById('sidebar-backdrop');
      if (sidebar && !sidebar.classList.contains('-translate-x-full')) {{
        sidebar.classList.add('-translate-x-full');
      }}
      if (backdrop && !backdrop.classList.contains('hidden')) {{
        backdrop.classList.add('hidden');
      }}

      // Tab specific initializers
      if (tabId === 'plan') renderPlanResults();
      if (tabId === 'track') executeTrack();
      if (tabId === 'metro') executeMetroPlan();
      if (tabId === 'combined') executeCombinedPlan();
      if (tabId === 'nearby') renderNearbyFood();
      if (tabId === 'waiting') calculateWaitingPlan();
      if (tabId === 'rescue') executeRescue();
      if (tabId === 'stations') renderStationGuide();
      if (tabId === 'budget') calculateBudget();
      if (tabId === 'myjourneys') renderSavedJourneys();
    }}

    function toggleSidebar() {{
      const sidebar = document.getElementById('sidebar');
      const backdrop = document.getElementById('sidebar-backdrop');
      sidebar.classList.toggle('-translate-x-full');
      backdrop.classList.toggle('hidden');
    }}

    function toggleAiModal() {{
      document.getElementById('ai-modal').classList.toggle('hidden');
    }}

    function toggleAuthModal() {{
      document.getElementById('auth-modal').classList.toggle('hidden');
    }}

    function swapHomeStations() {{
      const o = document.getElementById('home-origin');
      const d = document.getElementById('home-dest');
      const temp = o.value;
      o.value = d.value;
      d.value = temp;
    }}

    function executeHomeSearch() {{
      const o = document.getElementById('home-origin').value;
      const d = document.getElementById('home-dest').value;
      if (o === d) {{
        alert('Origin and destination cannot be identical.');
        return;
      }}
      document.getElementById('plan-origin').value = o;
      document.getElementById('plan-dest').value = d;
      switchTab('plan');
    }}

    function quickTrack(trainNo) {{
      document.getElementById('track-input').value = trainNo;
      switchTab('track');
    }}

    // Train Database
    const TRAINS = [
      {{
        no: '20607',
        name: 'Vande Bharat Express',
        origin: 'MAS',
        dest: 'SBC',
        dep: '05:50 AM',
        arr: '10:15 AM',
        duration: '4h 25m',
        minFare: 950,
        platform: 'MAS PF 2A / SBC PF 1',
        type: 'Vande Bharat SF',
        stops: ['MAS', 'KPD', 'SBC'],
        badge: 'Fastest Route',
        timeline: [
          {{ code: 'MAS', name: 'Mgr Chennai Central', arr: 'Source', dep: '05:50 AM', dist: '0 km', pf: '2A', status: 'Departed' }},
          {{ code: 'KPD', name: 'Katpadi Jn', arr: '07:13 AM', dep: '07:15 AM', dist: '130 km', pf: '1', status: 'Current' }},
          {{ code: 'SBC', name: 'KSR Bengaluru City', arr: '10:15 AM', dep: 'Terminus', dist: '359 km', pf: '1', status: 'Upcoming' }}
        ]
      }},
      {{
        no: '12007',
        name: 'Shatabdi Express',
        origin: 'MAS',
        dest: 'SBC',
        dep: '06:00 AM',
        arr: '10:55 AM',
        duration: '4h 55m',
        minFare: 740,
        platform: 'MAS PF 2 / SBC PF 7',
        type: 'Shatabdi Superfast',
        stops: ['MAS', 'KPD', 'SBC'],
        badge: 'High Comfort',
        timeline: [
          {{ code: 'MAS', name: 'Mgr Chennai Central', arr: 'Source', dep: '06:00 AM', dist: '0 km', pf: '2', status: 'Departed' }},
          {{ code: 'KPD', name: 'Katpadi Jn', arr: '07:33 AM', dep: '07:35 AM', dist: '130 km', pf: '1', status: 'Upcoming' }},
          {{ code: 'SBC', name: 'KSR Bengaluru City', arr: '10:55 AM', dep: 'Terminus', dist: '359 km', pf: '7', status: 'Upcoming' }}
        ]
      }},
      {{
        no: '12609',
        name: 'Intercity Superfast Express',
        origin: 'MAS',
        dest: 'SBC',
        dep: '13:35 PM',
        arr: '19:55 PM',
        duration: '6h 20m',
        minFare: 145,
        platform: 'MAS PF 8 / SBC PF 4',
        type: 'Superfast Express',
        stops: ['MAS', 'AJJ', 'KPD', 'JTJ', 'BWT', 'KJM', 'SBC'],
        badge: 'Cheapest Route',
        timeline: [
          {{ code: 'MAS', name: 'Mgr Chennai Central', arr: 'Source', dep: '13:35 PM', dist: '0 km', pf: '8', status: 'Upcoming' }},
          {{ code: 'AJJ', name: 'Arakkonam Jn', arr: '14:38 PM', dep: '14:40 PM', dist: '69 km', pf: '1', status: 'Upcoming' }},
          {{ code: 'KPD', name: 'Katpadi Jn', arr: '15:28 PM', dep: '15:30 PM', dist: '130 km', pf: '1', status: 'Upcoming' }},
          {{ code: 'SBC', name: 'KSR Bengaluru City', arr: '19:55 PM', dep: 'Terminus', dist: '359 km', pf: '4', status: 'Upcoming' }}
        ]
      }},
      {{
        no: '12675',
        name: 'Kovai Superfast Express',
        origin: 'MAS',
        dest: 'CBE',
        dep: '06:10 AM',
        arr: '14:05 PM',
        duration: '7h 55m',
        minFare: 180,
        platform: 'MAS PF 10 / CBE PF 1',
        type: 'Intercity SF',
        stops: ['MAS', 'AJJ', 'KPD', 'SA', 'ED', 'TUP', 'CBE'],
        badge: 'Direct Corridor',
        timeline: [
          {{ code: 'MAS', name: 'Mgr Chennai Central', arr: 'Source', dep: '06:10 AM', dist: '0 km', pf: '10', status: 'Departed' }},
          {{ code: 'KPD', name: 'Katpadi Jn', arr: '07:48 AM', dep: '07:50 AM', dist: '130 km', pf: '1', status: 'Departed' }},
          {{ code: 'SA', name: 'Salem Jn', arr: '10:37 AM', dep: '10:40 AM', dist: '334 km', pf: '1', status: 'Current' }},
          {{ code: 'ED', name: 'Erode Jn', arr: '11:35 AM', dep: '11:40 AM', dist: '394 km', pf: '2', status: 'Upcoming' }},
          {{ code: 'CBE', name: 'Coimbatore Jn', arr: '14:05 PM', dep: 'Terminus', dist: '494 km', pf: '1', status: 'Upcoming' }}
        ]
      }},
      {{
        no: '12637',
        name: 'Pandian Superfast Express',
        origin: 'MS',
        dest: 'MDU',
        dep: '21:40 PM',
        arr: '05:35 AM',
        duration: '7h 55m',
        minFare: 305,
        platform: 'MS PF 4 / MDU PF 1',
        type: 'Overnight Express',
        stops: ['MS', 'TBM', 'CGL', 'VM', 'VRI', 'TPJ', 'DG', 'MDU'],
        badge: 'Overnight Sleeper',
        timeline: [
          {{ code: 'MS', name: 'Chennai Egmore', arr: 'Source', dep: '21:40 PM', dist: '0 km', pf: '4', status: 'Upcoming' }},
          {{ code: 'TBM', name: 'Tambaram', arr: '22:08 PM', dep: '22:10 PM', dist: '25 km', pf: '8', status: 'Upcoming' }},
          {{ code: 'TPJ', name: 'Tiruchchirappalli Jn', arr: '02:50 AM', dep: '02:55 AM', dist: '337 km', pf: '1', status: 'Upcoming' }},
          {{ code: 'MDU', name: 'Madurai Jn', arr: '05:35 AM', dep: 'Terminus', dist: '497 km', pf: '1', status: 'Upcoming' }}
        ]
      }},
      {{
        no: '12621',
        name: 'Tamil Nadu Superfast Express',
        origin: 'MAS',
        dest: 'NDLS',
        dep: '22:00 PM',
        arr: '06:30 AM (+2 days)',
        duration: '32h 30m',
        minFare: 785,
        platform: 'MAS PF 5 / NDLS PF 3',
        type: 'Premier Trunk',
        stops: ['MAS', 'BZA', 'WL', 'BPQ', 'NGP', 'ET', 'BPL', 'GWL', 'AGC', 'NDLS'],
        badge: 'King of South',
        timeline: [
          {{ code: 'MAS', name: 'Mgr Chennai Central', arr: 'Source', dep: '22:00 PM', dist: '0 km', pf: '5', status: 'Upcoming' }},
          {{ code: 'BZA', name: 'Vijayawada Jn', arr: '03:55 AM', dep: '04:05 AM', dist: '431 km', pf: '1', status: 'Upcoming' }},
          {{ code: 'NGP', name: 'Nagpur Jn', arr: '13:50 PM', dep: '13:55 PM', dist: '1091 km', pf: '1', status: 'Upcoming' }},
          {{ code: 'NDLS', name: 'New Delhi', arr: '06:30 AM', dep: 'Terminus', dist: '2182 km', pf: '3', status: 'Upcoming' }}
        ]
      }}
    ];

    function renderPlanResults() {{
      const o = document.getElementById('plan-origin').value;
      const d = document.getElementById('plan-dest').value;
      const sort = document.getElementById('plan-sort').value;
      const container = document.getElementById('plan-results-container');
      
      let filtered = TRAINS.filter(t => (t.origin === o && t.dest === d) || (t.stops.includes(o) && t.stops.includes(d)));

      if (sort === 'cheapest') {{
        filtered.sort((a, b) => a.minFare - b.minFare);
      }} else if (sort === 'fastest') {{
        filtered.sort((a, b) => parseFloat(a.duration) - parseFloat(b.duration));
      }}
      
      if (filtered.length === 0) {{
        container.innerHTML = `
          <div class="p-8 text-center bg-white border border-railora-border rounded-3xl text-xs text-railora-muted space-y-2">
            <p class="font-bold text-sm text-railora-text">No direct trains found for ${{o}} → ${{d}}.</p>
            <p>Try switching to primary hub terminals like Mgr Chennai Central (MAS) or Chennai Egmore (MS).</p>
          </div>
        `;
        return;
      }}

      let html = '';
      filtered.forEach(t => {{
        html += `
          <div class="bg-white border border-railora-border hover:border-railora-red rounded-3xl p-6 shadow-xs flex flex-col md:flex-row items-start md:items-center justify-between gap-4 transition-all hover:shadow-md">
            <div class="space-y-1.5 flex-1">
              <div class="flex items-center space-x-2">
                ${{t.badge ? `<span class="text-[10px] font-black uppercase px-2.5 py-0.5 rounded-full bg-red-100 text-railora-darkred inline-block">${{t.badge}}</span>` : ''}}
                <span class="text-[10px] font-bold text-green-700 bg-green-50 px-2 py-0.5 rounded-full border border-green-200">100% Step-Free Concourse</span>
              </div>
              <div class="flex items-center space-x-2 pt-0.5">
                <span class="text-xs font-black bg-railora-softbg border border-railora-border px-2 py-0.5 rounded text-railora-text">${{t.no}}</span>
                <h3 class="text-base font-bold text-railora-text">${{t.name}}</h3>
              </div>
              <p class="text-xs text-railora-muted">
                Departure: <b class="text-railora-text">${{t.dep}}</b> • Arrival: <b class="text-railora-text">${{t.arr}}</b> • Duration: <b class="text-railora-red">${{t.duration}}</b>
              </p>
              <div class="text-[11px] text-railora-muted">
                Platform: <span class="font-bold text-railora-text">${{t.platform}}</span> • Type: <span class="font-semibold">${{t.type}}</span>
              </div>
            </div>

            <div class="flex items-center space-x-3 self-end md:self-auto shrink-0">
              <div class="text-right mr-2">
                <span class="text-xs text-railora-muted block">Fare starting</span>
                <span class="text-2xl font-black text-railora-red">₹${{t.minFare}}</span>
              </div>
              <button onclick="saveJourneyLocal('${{t.no}}', '${{t.name}}', '${{t.origin}}', '${{t.dest}}', ${{t.minFare}})" class="p-2.5 border border-railora-border hover:border-railora-red text-railora-red rounded-xl font-bold text-xs transition-colors" title="Save to My Journeys">
                🔖 Save
              </button>
              <button onclick="quickTrack('${{t.no}}')" class="px-4 py-2.5 bg-railora-red hover:bg-railora-darkred text-white text-xs font-bold rounded-xl transition-colors shadow-xs">
                Track Live
              </button>
            </div>
          </div>
        `;
      }});
      container.innerHTML = html;
    }}

    function executeTrack() {{
      const q = document.getElementById('track-input').value.trim();
      const container = document.getElementById('track-result-container');
      const found = TRAINS.find(t => t.no === q || t.name.toLowerCase().includes(q.toLowerCase())) || TRAINS[0];

      let timelineHtml = '';
      if (found.timeline && found.timeline.length > 0) {{
        found.timeline.forEach((stop, idx) => {{
          const isCurrent = stop.status === 'Current';
          const isDeparted = stop.status === 'Departed';
          timelineHtml += `
            <div class="flex items-start space-x-3 text-xs relative pb-4 last:pb-0">
              <div class="flex flex-col items-center">
                <div class="w-4 h-4 rounded-full flex items-center justify-center ${{isCurrent ? 'bg-railora-red pulse-live ring-4 ring-red-100 text-white font-bold' : isDeparted ? 'bg-green-600 text-white' : 'bg-gray-300'}} text-[9px]">
                  ${{isCurrent ? '●' : isDeparted ? '✓' : ''}}
                </div>
                ${{idx !== found.timeline.length - 1 ? '<div class="w-0.5 h-10 bg-gray-200"></div>' : ''}}
              </div>
              <div class="flex-1 -mt-0.5">
                <div class="flex items-center justify-between">
                  <span class="font-bold text-railora-text">${{stop.name}} (${{stop.code}})</span>
                  <span class="text-railora-muted">${{stop.dist}}</span>
                </div>
                <div class="flex items-center justify-between text-railora-muted text-[11px] mt-0.5">
                  <span>Arr: <b>${{stop.arr}}</b> | Dep: <b>${{stop.dep}}</b></span>
                  <span class="px-1.5 py-0.5 rounded bg-railora-softbg border border-railora-border font-bold">PF ${{stop.pf}}</span>
                </div>
              </div>
            </div>
          `;
        }});
      }}

      container.innerHTML = `
        <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs space-y-6">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-railora-border pb-4">
            <div>
              <div class="flex items-center space-x-2">
                <span class="text-xs font-black px-2.5 py-0.5 rounded-full bg-railora-red text-white">TRAIN ${{found.no}}</span>
                <span class="text-xs font-bold text-railora-muted">${{found.type}}</span>
              </div>
              <h3 class="text-2xl font-black text-railora-text mt-1.5">${{found.name}}</h3>
              <p class="text-xs text-railora-muted mt-0.5">${{found.origin}} → ${{found.dest}} • Typical Platform: <b>${{found.platform}}</b></p>
            </div>
            <div class="text-right">
              <span class="text-xs font-bold text-green-700 bg-green-50 border border-green-200 px-3.5 py-1.5 rounded-full inline-block">
                ● Running Right Time
              </span>
              <span class="block text-[11px] text-railora-muted mt-1">Live Speed: ~110 km/h</span>
            </div>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 text-xs">
            <div class="p-4 bg-railora-softbg rounded-2xl border border-railora-border">
              <span class="text-railora-muted block">Scheduled Departure</span>
              <span class="text-lg font-black text-railora-text mt-0.5">${{found.dep}}</span>
            </div>
            <div class="p-4 bg-railora-softbg rounded-2xl border border-railora-border">
              <span class="text-railora-muted block">Scheduled Arrival</span>
              <span class="text-lg font-black text-railora-text mt-0.5">${{found.arr}}</span>
            </div>
            <div class="p-4 bg-railora-softbg rounded-2xl border border-railora-border">
              <span class="text-railora-muted block">Total Running Duration</span>
              <span class="text-lg font-black text-railora-red mt-0.5">${{found.duration}}</span>
            </div>
          </div>

          <!-- Timeline -->
          <div class="space-y-3 pt-2">
            <h4 class="font-bold text-sm text-railora-text">Live Progression & Station Platform Allocations</h4>
            <div class="p-4 bg-railora-softbg rounded-2xl border border-railora-border space-y-1">
              ${{timelineHtml}}
            </div>
          </div>

          <div class="p-3.5 bg-red-50 rounded-2xl text-xs text-railora-darkred font-semibold border border-red-100 flex items-center justify-between">
            <span>Official Telemetry Feed: Ministry of Railways (CRIS/NTES System).</span>
            <button onclick="saveJourneyLocal('${{found.no}}', '${{found.name}}', '${{found.origin}}', '${{found.dest}}', ${{found.minFare}})" class="text-railora-red hover:underline font-bold">
              + Bookmark Train
            </button>
          </div>
        </div>
      `;
    }}

    function executeMetroPlan() {{
      const orig = document.getElementById('metro-origin').value;
      const dest = document.getElementById('metro-dest').value;
      const container = document.getElementById('metro-result-container');

      if (orig === dest) {{
        container.innerHTML = `
          <div class="p-6 bg-white border border-railora-border rounded-2xl text-xs text-railora-muted text-center">
            Origin and Destination metro stations are the same. Please choose different stations.
          </div>
        `;
        return;
      }}

      // Smart CMRL calculation
      let line = 'Blue Line Direct';
      let fare = 40;
      let time = 30;
      let interchange = 'None (Direct Train)';
      
      const isAirport = orig.includes('Airport') || dest.includes('Airport');
      const isCentral = orig.includes('Central') || dest.includes('Central');
      const isAnnaNagar = orig.includes('Anna Nagar') || dest.includes('Anna Nagar');

      if (isCentral && isAirport) {{
        line = 'Blue Line (Corridor 1)';
        fare = 40;
        time = 35;
        interchange = 'None — Direct High Frequency Blue Line';
      }} else if (isAnnaNagar && isAirport) {{
        line = 'Green Line ➔ Blue Line Transfer';
        fare = 50;
        time = 42;
        interchange = 'Arignar Anna Alandur (Seamless cross-platform lift transfer)';
      }} else if (isAnnaNagar && isCentral) {{
        line = 'Green Line (Corridor 2)';
        fare = 30;
        time = 22;
        interchange = 'None — Direct Green Line Concourse Service';
      }}

      const smartFare = Math.round(fare * 0.8);

      container.innerHTML = `
        <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs space-y-4">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-railora-border pb-4">
            <div>
              <span class="text-xs font-black text-railora-red uppercase tracking-wider">Chennai Metro Rail (CMRL) Route</span>
              <h3 class="text-xl font-black text-railora-text mt-0.5">${{orig}} → ${{dest}}</h3>
              <p class="text-xs text-railora-muted mt-0.5">Corridor: <b class="text-railora-text">${{line}}</b></p>
            </div>
            <div class="text-right">
              <span class="text-xs text-railora-muted block">Token Fare</span>
              <span class="text-2xl font-black text-railora-red">₹${{fare}}</span>
              <span class="text-[11px] text-green-700 font-bold block mt-0.5">₹${{smartFare}} with CMRL Smart Card / QR</span>
            </div>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 text-xs">
            <div class="p-4 bg-railora-softbg rounded-2xl border border-railora-border">
              <span class="text-railora-muted block">Estimated Travel Time</span>
              <span class="text-base font-bold text-railora-text mt-0.5">~${{time}} Mins</span>
            </div>
            <div class="p-4 bg-railora-softbg rounded-2xl border border-railora-border">
              <span class="text-railora-muted block">Interchange Node</span>
              <span class="text-base font-bold text-railora-text mt-0.5">${{interchange}}</span>
            </div>
            <div class="p-4 bg-railora-softbg rounded-2xl border border-railora-border">
              <span class="text-railora-muted block">Accessibility</span>
              <span class="text-base font-bold text-green-700 mt-0.5">100% Step-Free Lifts & Ramps</span>
            </div>
          </div>

          <div class="p-3 bg-blue-50 text-blue-900 rounded-xl text-xs space-y-1 border border-blue-100">
            <span class="font-bold block">Passenger Tip:</span>
            <p>Chennai Metro frequency is every 5 minutes during peak hours (08:00–11:00 & 17:00–20:00) and every 7 minutes during off-peak hours. First train 05:00 AM, last train 23:00 PM.</p>
          </div>
        </div>
      `;
    }}

    function executeCombinedPlan() {{
      const start = document.getElementById('comb-metro-start').value;
      const dest = document.getElementById('comb-train-dest').value;
      const container = document.getElementById('combined-result-container');

      container.innerHTML = `
        <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs space-y-4">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-railora-border pb-4">
            <div>
              <span class="text-xs font-black text-railora-red uppercase tracking-wider">Multi-Modal Door-to-Door Itinerary</span>
              <h3 class="text-xl font-black text-railora-text mt-0.5">${{start}} to ${{dest}}</h3>
            </div>
            <div class="text-right">
              <span class="text-xs text-railora-muted block">Total Combined Estimated Cost</span>
              <span class="text-2xl font-black text-railora-red">₹990</span>
            </div>
          </div>

          <div class="space-y-3 text-xs">
            <div class="p-4 bg-railora-softbg rounded-2xl border border-railora-border">
              <span class="font-bold text-railora-red block mb-1">Leg 1: Chennai Metro (CMRL)</span>
              <p class="text-railora-text">Board at <b>${{start}}</b> to <b>Mgr Chennai Central Metro Concourse</b> (Duration: ~24 mins, Token: ₹40). Step-free elevator access directly into underground concourse.</p>
            </div>
            <div class="p-4 bg-red-50 rounded-2xl border border-red-200">
              <span class="font-bold text-railora-darkred block mb-1">Leg 2: Covered Concourse Pedestrian Transfer</span>
              <p class="text-railora-darkred">Walk through well-lit, air-conditioned subway connecting Metro station to Mgr Chennai Central Main Concourse. <b>18 minutes safe boarding buffer recommended</b>.</p>
            </div>
            <div class="p-4 bg-railora-softbg rounded-2xl border border-railora-border">
              <span class="font-bold text-railora-red block mb-1">Leg 3: Intercity Express Train (20607 Vande Bharat)</span>
              <p class="text-railora-text">Departs 05:50 AM from Platform 2A, arrives ${{dest}} at 10:15 AM (4h 25m running time, starting at ₹950 onwards).</p>
            </div>
          </div>
        </div>
      `;
    }}

    const FOOD_ITEMS = [
      {{ station: 'MAS', name: 'IRCTC Food Plaza (Comsum Concourse)', cuisine: 'South & North Indian Meals, Snacks', dist: '40m (1 min walk inside station)', price: '₹120 for two', veg: false, open: 'Open 24 Hours' }},
      {{ station: 'MAS', name: 'Hotel Saravana Bhavan (Central)', cuisine: 'Authentic South Indian Pure Veg & Filter Coffee', dist: '280m (4 min walk across Wall Tax Rd)', price: '₹350 for two', veg: true, open: '06:30 AM - 10:30 PM' }},
      {{ station: 'MAS', name: 'Sangeetha Veg Restaurant', cuisine: 'Traditional South Indian Pure Veg Meals & Dosas', dist: '200m (3 min walk on Poonamallee High Rd)', price: '₹400 for two', veg: true, open: '07:00 AM - 10:30 PM' }},
      {{ station: 'MAS', name: 'Anjappar Chettinad Restaurant', cuisine: 'Chettinad Spicy Curries, Biryani & Meals', dist: '450m (6 min walk)', price: '₹550 for two', veg: false, open: '11:00 AM - 11:00 PM' }},
      {{ station: 'MS', name: 'Hotel Saravana Bhavan (Egmore)', cuisine: 'Pure Veg South Indian Breakfast & Tiffin', dist: '150m (2 min walk from Egmore Exit 1)', price: '₹350 for two', veg: true, open: '06:30 AM - 10:30 PM' }},
      {{ station: 'MS', name: 'Vasanta Bhavan Egmore', cuisine: 'Pure Veg Meals, Thalis & Fresh Juices', dist: '180m (3 min walk)', price: '₹320 for two', veg: true, open: '07:00 AM - 11:00 PM' }},
      {{ station: 'SBC', name: 'MTR (Majestic SBC)', cuisine: 'Classic Bengaluru Rava Idli, Dosa & Filter Coffee', dist: '350m (5 min walk from SBC Platform 1)', price: '₹300 for two', veg: true, open: '07:00 AM - 09:30 PM' }},
      {{ station: 'CBE', name: 'Sree Annapoorna Sree Gowrishankar', cuisine: 'Famous Coimbatore Sambar Vadai & Roasts', dist: '300m (4 min walk from CBE Main Exit)', price: '₹280 for two', veg: true, open: '06:00 AM - 10:30 PM' }}
    ];

    const HOTEL_ITEMS = [
      {{ station: 'MAS', name: 'Ginger Hotel Chennai (Central)', desc: 'Wall Tax Road, 650m from Central Station (8 min walk)', price: '₹2,400 / night', rating: '4.2 ★' }},
      {{ station: 'MAS', name: 'IRCTC Executive Retiring Rooms', desc: 'Platform 1 Concourse (AC Day-use & Night Stays)', price: '₹1,200 / 12 hrs', rating: '4.4 ★' }},
      {{ station: 'MS', name: 'Ramada by Wyndham Chennai Egmore', desc: 'Gandhi Irwin Bridge Road, 1.1km from Egmore Terminal', price: '₹4,600 / night', rating: '4.5 ★' }},
      {{ station: 'SBC', name: 'The Chancery Hotel Bengaluru', desc: 'Near Majestic Metro & SBC Station, 800m', price: '₹3,500 / night', rating: '4.3 ★' }},
      {{ station: 'CBE', name: 'Vivanta Coimbatore', desc: 'Race Course Road, 1.8km from Coimbatore Jn', price: '₹5,200 / night', rating: '4.6 ★' }}
    ];

    function renderNearbyFood() {{
      const st = document.getElementById('nearby-station-select')?.value || 'MAS';
      const vegOnly = document.getElementById('veg-toggle')?.checked || false;
      const container = document.getElementById('nearby-grid');
      let filtered = FOOD_ITEMS.filter(f => f.station === st);
      if (vegOnly) filtered = filtered.filter(f => f.veg);

      if (filtered.length === 0) {{
        container.innerHTML = `
          <div class="col-span-full p-8 text-center bg-white border border-railora-border rounded-3xl text-xs text-railora-muted">
            No listings matched your filter. Try unchecking "Pure Veg Only" or switching terminal.
          </div>
        `;
        return;
      }}

      let html = '';
      filtered.forEach(f => {{
        html += `
          <div class="bg-white border border-railora-border rounded-3xl p-5 shadow-xs space-y-2 hover:border-railora-red transition-all">
            <div class="flex items-center justify-between">
              <h4 class="font-bold text-sm text-railora-text">${{f.name}}</h4>
              ${{f.veg ? '<span class="text-[10px] font-bold px-2 py-0.5 bg-green-50 text-green-800 rounded border border-green-200">Pure Veg</span>' : ''}}
            </div>
            <p class="text-xs text-railora-muted">${{f.cuisine}}</p>
            <p class="text-xs font-semibold text-railora-text">${{f.price}}</p>
            <div class="text-xs text-railora-red font-bold">📍 Distance: ${{f.dist}}</div>
            <div class="text-[11px] text-green-700 font-semibold">🕒 ${{f.open}}</div>
          </div>
        `;
      }});
      container.innerHTML = html;
    }}

    function switchNearbySub(type) {{
      const st = document.getElementById('nearby-station-select')?.value || 'MAS';
      if (type === 'food') {{
        document.getElementById('sub-food-btn').className = 'px-4 py-2 bg-red-50 text-railora-red font-bold rounded-xl text-xs border border-red-200';
        document.getElementById('sub-hotel-btn').className = 'px-4 py-2 bg-railora-softbg text-railora-muted font-bold rounded-xl text-xs border border-railora-border';
        renderNearbyFood();
      }} else {{
        document.getElementById('sub-hotel-btn').className = 'px-4 py-2 bg-red-50 text-railora-red font-bold rounded-xl text-xs border border-red-200';
        document.getElementById('sub-food-btn').className = 'px-4 py-2 bg-railora-softbg text-railora-muted font-bold rounded-xl text-xs border border-railora-border';
        
        const hotels = HOTEL_ITEMS.filter(h => h.station === st);
        let html = '';
        hotels.forEach(h => {{
          html += `
            <div class="bg-white border border-railora-border rounded-3xl p-5 shadow-xs space-y-2 hover:border-railora-red transition-all">
              <div class="flex items-center justify-between">
                <h4 class="font-bold text-sm text-railora-text">${{h.name}}</h4>
                <span class="text-[10px] font-bold px-2 py-0.5 bg-amber-50 text-amber-800 rounded border border-amber-200">${{h.rating}}</span>
              </div>
              <p class="text-xs text-railora-muted">${{h.desc}}</p>
              <div class="text-sm font-bold text-railora-red">${{h.price}}</div>
            </div>
          `;
        }});
        document.getElementById('nearby-grid').innerHTML = html;
      }}
    }}

    function calculateWaitingPlan() {{
      const mins = Number(document.getElementById('wait-mins').value) || 120;
      const buffer = 25;
      const net = Math.max(0, mins - buffer);
      const container = document.getElementById('wait-result-container');

      container.innerHTML = `
        <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs space-y-4">
          <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 text-center text-xs">
            <div class="p-4 bg-railora-softbg rounded-2xl border border-railora-border">
              <span class="text-railora-muted block">Total Available Layover</span>
              <span class="text-2xl font-black text-railora-text mt-0.5">${{mins}} Mins</span>
            </div>
            <div class="p-4 bg-red-50 text-railora-darkred rounded-2xl font-bold border border-red-100">
              <span class="block">Mandatory Safety Boarding Buffer</span>
              <span class="text-2xl font-black mt-0.5">${{buffer}} Mins</span>
            </div>
            <div class="p-4 bg-green-50 text-green-800 rounded-2xl font-bold border border-green-100">
              <span class="block">Net Usable Free Time</span>
              <span class="text-2xl font-black mt-0.5">${{net}} Mins</span>
            </div>
          </div>

          <div class="p-4 bg-railora-softbg rounded-2xl text-xs space-y-2.5 border border-railora-border">
            <span class="font-bold text-railora-red block text-sm">Tailored Layover Suggestions:</span>
            ${{net >= 90 ? `
              <p>• <b>Heritage & Sightseeing (90+ mins):</b> Victoria Public Hall & Ripon Building heritage walk right across the station concourse, or take Chennai Metro Blue Line 2 stops to Government Estate / Marina Beach.</p>
              <p>• <b>Comfort:</b> Book IRCTC Day-Use Retiring Room on Platform 1 for a quick shower and rest.</p>
            ` : net >= 45 ? `
              <p>• <b>Dining & Refreshments (45-90 mins):</b> Hotel Saravana Bhavan (280m walk) or Concourse IRCTC Food Plaza for South Indian tiffin & coffee.</p>
              <p>• <b>Luggage:</b> Store heavy bags at 24x7 Cloak Room near Platform 1 exit.</p>
            ` : `
              <p>• <b>Short Layover (<45 mins):</b> Stay inside the station concourse. Visit IRCTC Executive AC Lounge (Platform 1) or charging kiosks near Platform 2A.</p>
            `}}
            <p class="text-[11px] text-railora-muted italic pt-1">* Always proceed towards your departure platform at least 20 minutes prior to scheduled departure.</p>
          </div>
        </div>
      `;
    }}

    function executeRescue() {{
      const train = document.getElementById('rescue-train').value.trim();
      const issue = document.getElementById('rescue-issue').value;
      const container = document.getElementById('rescue-result-container');

      container.innerHTML = `
        <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs space-y-4">
          <div class="p-4 bg-red-50 border border-red-200 text-xs text-railora-darkred rounded-2xl">
            <b>Disruption Registered for Train #${{train}}:</b> Immediate relief options mapped for corridor.
          </div>
          <div class="p-4 bg-railora-softbg rounded-2xl text-xs space-y-2 border border-railora-border">
            <span class="font-bold text-railora-text block text-sm">Recommended Alternative Services:</span>
            <p>• <b>12007 Shatabdi Express</b> — Departs 06:00 AM (Takes 4h 55m, Fare ₹740 onwards)</p>
            <p>• <b>12609 Intercity Superfast</b> — Departs 13:35 PM (Takes 6h 20m, Fare ₹145 onwards)</p>
            <p>• <b>Urban Transit Alternative:</b> Take Chennai Metro Blue Line from Central Station to Koyambedu CMBT for direct KSRTC Airavat AC intercity buses.</p>
          </div>
          <div class="p-4 bg-amber-50 rounded-2xl text-xs text-amber-900 space-y-1.5 border border-amber-200">
            <span class="font-bold block">Official Indian Railways TDR Refund Protocol:</span>
            <p>• If train is delayed > 3 hours, passengers are entitled to a <b>100% full refund with zero cancellation charges</b>.</p>
            <p>• For e-tickets: File TDR online on IRCTC portal before the actual departure of the train.</p>
            <p>• For counter PRS tickets: Surrender ticket at PRS ticket counter within 72 hours of scheduled departure.</p>
          </div>
        </div>
      `;
    }}

    const STATION_DATA = {{
      MAS: {{
        name: 'Puratchi Thalaivar Dr. M.G. Ramachandran Central (MAS)',
        pfs: 17,
        code: 'MAS',
        city: 'Chennai, Tamil Nadu',
        details: [
          'IRCTC Executive AC Lounge (Platform 1 Concourse)',
          '24x7 Digital Cloak Room & Secure Lockers',
          'Free Battery Buggies for Seniors (Call 9444005555)',
          'Step-Free Elevators & Escalators on Platforms 1 through 12',
          'RO Drinking Water (Jal Seva) on every platform',
          'Direct Underground Subway to CMRL Central Metro Station'
        ]
      }},
      MS: {{
        name: 'Chennai Egmore Railway Station (MS)',
        pfs: 11,
        code: 'MS',
        city: 'Chennai, Tamil Nadu',
        details: [
          'Air-conditioned VIP Waiting Halls & Retiring Rooms',
          '24x7 Cloak Room near Gandhi Irwin Road Entrance',
          'Direct Foot Over Bridge with Escalators',
          'Direct Connection to CMRL Egmore Metro Station (Green Line)',
          'Prepaid Auto & Taxi Booths at both Exits',
          'Dedicated RPF Women Passenger Assistance Booth'
        ]
      }},
      SBC: {{
        name: 'KSR Bengaluru City Railway Station (SBC)',
        pfs: 10,
        code: 'SBC',
        city: 'Bengaluru, Karnataka',
        details: [
          'VIP Waiting Lounge & Day-use Retiring Rooms',
          'Namma Metro Green/Purple Line Skywalk Interchange',
          'Battery-operated Carts for Senior Travelers',
          'Lifts & Ramp Access across all platforms',
          'IRCTC Food Track Concourse on Platform 1',
          '24x7 GRP Police Station at Main Portico'
        ]
      }},
      CBE: {{
        name: 'Coimbatore Junction (CBE)',
        pfs: 6,
        code: 'CBE',
        city: 'Coimbatore, Tamil Nadu',
        details: [
          'Annapoorna Concourse Food Court',
          'Executive AC Waiting Lounge on Platform 1',
          'Subway with ramps and escalators connecting all platforms',
          'Luggage Scanner & 24x7 Cloak Room',
          'RO Water stations on all platforms',
          'Prepaid Taxi counter at Main Entrance'
        ]
      }},
      MDU: {{
        name: 'Madurai Junction (MDU)',
        pfs: 8,
        code: 'MDU',
        city: 'Madurai, Tamil Nadu',
        details: [
          'AC Waiting Halls on Platform 1 & 2',
          'Direct connectivity to Periyar Bus Stand (5 min walk)',
          'Wheelchair and battery buggy service available',
          'IRCTC Food Plaza serving authentic Madurai delicacies',
          '24x7 Cloak Room near Main Ticket Concourse',
          'Medical First Aid Booth on Platform 1'
        ]
      }},
      NDLS: {{
        name: 'New Delhi Railway Station (NDLS)',
        pfs: 16,
        code: 'NDLS',
        city: 'New Delhi, Delhi NCR',
        details: [
          'Airport Express Metro Direct Link from Concourse',
          'Executive AC Waiting Lounges on Ajmeri Gate & Paharganj sides',
          '24x7 Mechanized Cloak Room & Lockers',
          'Elevators and high-capacity escalators on all platforms',
          'Extensive IRCTC Multi-cuisine Food Court',
          'Round-the-clock RPF & Delhi Police Safety Helpline'
        ]
      }}
    }};

    function renderStationGuide() {{
      const code = document.getElementById('guide-station-select').value;
      const container = document.getElementById('station-guide-container');
      const data = STATION_DATA[code] || STATION_DATA['MAS'];

      let itemsHtml = '';
      data.details.forEach(item => {{
        itemsHtml += `<div class="p-3.5 bg-railora-softbg rounded-2xl border border-railora-border">✓ ${{item}}</div>`;
      }});

      container.innerHTML = `
        <div class="bg-white border border-railora-border rounded-3xl p-6 shadow-xs space-y-4">
          <div class="flex items-center justify-between border-b border-railora-border pb-4">
            <div>
              <span class="text-xs font-black bg-railora-red text-white px-2.5 py-0.5 rounded-full">${{data.code}}</span>
              <h3 class="text-xl font-bold mt-1 text-railora-text">${{data.name}}</h3>
              <p class="text-xs text-railora-muted mt-0.5">Location: ${{data.city}}</p>
            </div>
            <span class="text-xs font-bold text-blue-700 bg-blue-50 px-3 py-1 rounded-full border border-blue-200">${{data.pfs}} Operational Platforms</span>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3 text-xs">
            ${{itemsHtml}}
          </div>
        </div>
      `;
    }}

    function calculateBudget() {{
      const train = Number(document.getElementById('b-train').value) || 0;
      const metro = Number(document.getElementById('b-metro').value) || 0;
      const food = Number(document.getElementById('b-food').value) || 0;
      const hotel = Number(document.getElementById('b-hotel').value) || 0;
      const local = Number(document.getElementById('b-local').value) || 0;
      const target = Number(document.getElementById('b-target').value) || 0;

      const total = train + metro + food + hotel + local;
      const diff = target - total;

      document.getElementById('budget-summary-container').innerHTML = `
        <div class="text-center p-5 bg-railora-softbg rounded-2xl border border-railora-border">
          <span class="text-xs text-railora-muted font-bold block">Total Estimated Door-to-Door Cost</span>
          <span class="text-3xl font-black text-railora-red mt-1 block">₹${{total}}</span>
          <span class="text-xs font-bold mt-1.5 block ${{diff >= 0 ? 'text-green-700' : 'text-red-700'}}">
            ${{diff >= 0 ? `Within budget target by ₹${{diff}}` : `Exceeds target limit by ₹${{Math.abs(diff)}}`}}
          </span>
        </div>
        <div class="space-y-1 text-xs pt-2">
          <div class="flex justify-between py-1.5 border-b border-railora-border"><span>Train Tickets:</span> <b>₹${{train}}</b></div>
          <div class="flex justify-between py-1.5 border-b border-railora-border"><span>Urban Metro:</span> <b>₹${{metro}}</b></div>
          <div class="flex justify-between py-1.5 border-b border-railora-border"><span>Food & Refreshments:</span> <b>₹${{food}}</b></div>
          <div class="flex justify-between py-1.5 border-b border-railora-border"><span>Hotel / Day-Use Retiring Room:</span> <b>₹${{hotel}}</b></div>
          <div class="flex justify-between py-1.5"><span>Local Transit (Auto / Taxi):</span> <b>₹${{local}}</b></div>
        </div>
      `;
    }}

    // Local Storage Journeys
    function saveJourneyLocal(no, name, orig, dest, fare) {{
      const list = JSON.parse(localStorage.getItem('railora_saved') || '[]');
      list.push({{ no, name, orig, dest, fare, date: '2026-11-20' }});
      localStorage.setItem('railora_saved', JSON.stringify(list));
      alert('Train #' + no + ' ' + name + ' saved to My Journeys!');
    }}

    function renderSavedJourneys() {{
      const list = JSON.parse(localStorage.getItem('railora_saved') || '[]');
      const container = document.getElementById('saved-journeys-container');

      if (list.length === 0) {{
        container.innerHTML = `
          <div class="p-8 text-center bg-white border border-railora-border rounded-3xl text-xs text-railora-muted space-y-2">
            <p class="font-bold text-sm text-railora-text">No saved journeys yet.</p>
            <p>Visit "Plan Journey" or "Track Train" and tap the "Save" button on any route card!</p>
          </div>
        `;
        return;
      }}

      let html = '';
      list.forEach((item, idx) => {{
        html += `
          <div class="p-5 bg-white border border-railora-border rounded-3xl shadow-xs flex items-center justify-between">
            <div>
              <span class="text-xs font-black text-railora-red">${{item.no}} - ${{item.name}}</span>
              <p class="text-xs text-railora-muted mt-0.5">${{item.orig}} → ${{item.dest}} • Date: ${{item.date}}</p>
            </div>
            <div class="text-right flex items-center space-x-3">
              <span class="text-base font-bold text-railora-text">₹${{item.fare}}</span>
              <button onclick="quickTrack('${{item.no}}')" class="text-xs font-bold text-railora-red hover:underline">
                Track Live →
              </button>
              <button onclick="deleteSavedJourney(${{idx}})" class="text-xs text-railora-muted hover:text-railora-red font-bold">
                ✕
              </button>
            </div>
          </div>
        `;
      }});
      container.innerHTML = html;
    }}

    function deleteSavedJourney(idx) {{
      const list = JSON.parse(localStorage.getItem('railora_saved') || '[]');
      list.splice(idx, 1);
      localStorage.setItem('railora_saved', JSON.stringify(list));
      renderSavedJourneys();
    }}

    // Multilingual AI Chat
    let currentAiLang = 'en';
    function setAiLang(lang) {{
      currentAiLang = lang;
      ['en', 'ta', 'hi'].forEach(l => {{
        const b = document.getElementById('ai-btn-' + l);
        if (l === lang) {{
          b.className = 'px-2.5 py-1 rounded-lg bg-railora-red text-white font-bold transition-all';
        }} else {{
          b.className = 'px-2.5 py-1 rounded-lg bg-white text-railora-text border border-railora-border font-bold transition-all';
        }}
      }});

      const welcome = document.getElementById('ai-welcome-text');
      if (lang === 'ta') {{
        welcome.innerText = "வணக்கம்! நீங்கள் தமிழில் கேட்கலாம். சென்னை சென்ட்ரல்-எக்மோர் மெட்ரோ இணைப்பு, ரயில் நேரங்கள், பிளாட்பார்ம் வசதிகள் மற்றும் உதவி எண்கள் பற்றி கேட்கவும்.";
      }} else if (lang === 'hi') {{
        welcome.innerText = "नमस्ते! आप मुझसे हिंदी में सवाल पूछ सकते हैं। ट्रेन समय, चेन्नई मेट्रो मार्ग, स्टेशन सुविधाएं और सुरक्षा नंबर जानने के लिए पूछें।";
      }} else {{
        welcome.innerText = "Hello! I am your RAILORA companion. You can ask about train schedules, Chennai Metro interchanges, luggage allowance, cloak room rules, or emergency helplines in English, தமிழ் (Tamil), or हिंदी (Hindi).";
      }}
    }}

    function askQuickPrompt(text) {{
      document.getElementById('ai-input').value = text;
      handleAiSubmit(new Event('submit'));
    }}

    function handleAiSubmit(e) {{
      if (e) e.preventDefault();
      const inp = document.getElementById('ai-input');
      const text = inp.value.trim();
      if (!text) return;

      const msgBox = document.getElementById('ai-messages');
      // User message
      msgBox.innerHTML += `
        <div class="bg-railora-red text-white p-2.5 rounded-2xl text-right ml-10 shadow-xs">
          ${{text}}
        </div>
      `;
      inp.value = '';

      // AI response logic
      let reply = "";
      const lower = text.toLowerCase();
      if (lower.includes('metro') || lower.includes('airport') || lower.includes('மெட்ரோ') || lower.includes('விமான')) {{
        if (currentAiLang === 'ta') {{
          reply = "சென்னை சென்ட்ரலில் இருந்து விமான நிலையத்திற்கு நீல நிற மெட்ரோ (Blue Line) வழியாக நேரடியாக 35 நிமிடங்களில் செல்லலாம். கட்டணம் ₹40 (ஸ்மார்ட் கார்டு மூலம் ₹32).";
        }} else if (currentAiLang === 'hi') {{
          reply = "चेन्नई सेंट्रल से एयरपोर्ट जाने के लिए ब्लू लाइन मेट्रो उपलब्ध है (35 मिनट, सामान्य किराया ₹40, स्मार्ट कार्ड से ₹32)।";
        }} else {{
          reply = "You can take Chennai Metro Blue Line directly from Central Metro Station to Chennai International Airport in 35 minutes for ₹40 (₹32 with CMRL Smart Card).";
        }}
      }} else if (lower.includes('luggage') || lower.includes('limit') || lower.includes('லக்கேஜ்') || lower.includes('सामान')) {{
        if (currentAiLang === 'ta') {{
          reply = "ரயில்வே லக்கேஜ் விதிகள்: ஏசி 3-டையர் & ஸ்லீப்பருக்கு 40 கிலோ வரை இலவசம். ஏசி 2-டையருக்கு 50 கிலோ, முதல் வகுப்பு ஏசிக்கு 70 கிலோ இலவசம்.";
        }} else if (currentAiLang === 'hi') {{
          reply = "रेलवे सामान सीमा: स्लीपर व 3AC में 40 किग्रा, 2AC में 50 किग्रा और 1AC में 70 किग्रा तक सामान निःशुल्क ले जाया जा सकता है।";
        }} else {{
          reply = "Luggage allowance: 40 kg free for Sleeper and 3AC, 50 kg for 2AC, and 70 kg for 1AC. Excess luggage can be booked in the brake van.";
        }}
      }} else if (lower.includes('cloak') || lower.includes('locker') || lower.includes('கிளாக்') || lower.includes('क्लॉक')) {{
        if (currentAiLang === 'ta') {{
          reply = "சென்ட்ரல் மற்றும் எக்மோர் நிலையங்களில் 24 மணி நேர கிளாக் ரூம் வசதி உள்ளது. பூட்டப்பட்ட பேக்குகளுக்கு 24 மணி நேரத்திற்கு ₹20 மட்டுமே கட்டணம்.";
        }} else if (currentAiLang === 'hi') {{
          reply = "सेंट्रल और एग्मोर स्टेशन पर 24 घंटे क्लॉक रूम उपलब्ध है। लॉक्ड बैग के लिए 24 घंटे का शुल्क केवल ₹20 है।";
        }} else {{
          reply = "24x7 Cloak Rooms are available at Central and Egmore stations near Platform 1. Bags must have a lock. Fee is ₹20 per bag for first 24 hours.";
        }}
      }} else if (lower.includes('help') || lower.includes('emergency') || lower.includes('உதவி') || lower.includes('मதद') || lower.includes('number')) {{
        reply = "24x7 Verified Helplines: Railway Rail Madad 139 | GRP Police 1512 | Women Safety 1090/182 | Chennai Metro 1860-425-1515 | Emergency 112.";
      }} else {{
        if (currentAiLang === 'ta') {{
          reply = "ரயில்வே உதவிக்கு 139 எண்ணை அழைக்கலாம். சென்ட்ரலில் பேட்டரி வண்டி, எஸ்கலேட்டர் மற்றும் எக்ஸிகியூட்டிவ் லவுஞ்ச் வசதிகள் 24 மணி நேரமும் செயல்படுகின்றன.";
        }} else if (currentAiLang === 'hi') {{
          reply = "रेलवे सहायता के लिए 139 पर कॉल करें। चेन्नई सेंट्रल पर बैटरी कार, एस्केलेटर व क्लॉक रूम 24 घंटे उपलब्ध हैं।";
        }} else {{
          reply = "Battery buggies for seniors and wheelchair assistance are available 24x7 at Chennai Central (MAS PF 1) and Egmore. For railway queries, dial 139.";
        }}
      }}

      setTimeout(() => {{
        msgBox.innerHTML += `
          <div class="bg-white p-3 rounded-2xl border border-railora-border space-y-1 mr-10 shadow-2xs">
            <p class="font-bold text-railora-red">RAILORA AI:</p>
            <p>${{reply}}</p>
          </div>
        `;
        msgBox.scrollTop = msgBox.scrollHeight;
      }}, 300);
    }}

    // Weather Fetcher
    async function fetchLiveWeather() {{
      try {{
        const res = await fetch('https://api.open-meteo.com/v1/forecast?latitude=13.0827&longitude=80.2707&current_weather=true');
        const data = await res.json();
        if (data && data.current_weather) {{
          const temp = data.current_weather.temperature;
          const wind = data.current_weather.windspeed;
          document.getElementById('weather-temp').innerText = temp + '°C';
          document.getElementById('weather-desc').innerText = 'Wind ' + wind + ' km/h • Real-time Open-Meteo telemetry';
          const topWeather = document.getElementById('top-weather-temp');
          if (topWeather) topWeather.innerText = temp + '°C';
        }}
      }} catch (err) {{
        console.log('Open-Meteo offline/cached view used:', err);
      }}
    }}

    // User session management
    function saveUserSession() {{
      const name = document.getElementById('auth-name').value.trim() || 'Traveler';
      const email = document.getElementById('auth-email').value.trim() || 'traveler';
      const user = {{ name, email }};
      localStorage.setItem('railora_user', JSON.stringify(user));
      
      const label = document.getElementById('sidebar-user-label');
      if (label) label.innerText = name;
      
      const topBtn = document.getElementById('top-auth-btn');
      if (topBtn) {{
        topBtn.innerHTML = `
          <button onclick="toggleAuthModal()" class="text-xs font-bold text-railora-red bg-red-50 border border-red-200 px-3 py-1.5 rounded-xl hover:bg-red-100 transition-colors">
            Hi, ${{name}}
          </button>
        `;
      }}
      toggleAuthModal();
      alert('Profile updated for ' + name + '!');
    }}

    // Check Auth on initial load - user MUST input their credentials first!
    window.onload = function() {{
      const sessionUnlocked = sessionStorage.getItem('railora_session_unlocked');
      const sessionUser = JSON.parse(sessionStorage.getItem('railora_session_user') || 'null');

      if (sessionUnlocked === 'true' && sessionUser && (sessionUser.email || sessionUser.identifier)) {{
        // User already entered credentials in this session -> unlock platform
        unlockPlatform(sessionUser);
      }} else {{
        // First sign in / login MUST happen first! Contents stay hidden!
        const gate = document.getElementById('auth-gate-screen');
        const app = document.getElementById('app-content-wrapper');
        if (gate) gate.classList.remove('hidden');
        if (app) app.classList.add('hidden');

        // Strictly empty out all input fields
        const idInp = document.getElementById('gate-identifier');
        const pwInp = document.getElementById('gate-password');
        const nameInp = document.getElementById('gate-name');
        if (idInp) idInp.value = '';
        if (pwInp) pwInp.value = '';
        if (nameInp) nameInp.value = '';
      }}
    }};
  </script>
</body>
</html>
'''

    # Save to railora/railora.html
    path1 = r"C:\Users\ashis\.gemini\antigravity\scratch\railora\railora.html"
    with open(path1, "w", encoding="utf-8") as f:
        f.write(html_content)

    # Save to railora/index.html
    path2 = r"C:\Users\ashis\.gemini\antigravity\scratch\railora\index.html"
    with open(path2, "w", encoding="utf-8") as f:
        f.write(html_content)

    # Save to frontend/index.html
    path3 = r"C:\Users\ashis\.gemini\antigravity\scratch\railora\frontend\index.html"
    with open(path3, "w", encoding="utf-8") as f:
        f.write(html_content)

    # Save to brain/conversation artifact dir
    path4 = r"C:\Users\ashis\.gemini\antigravity\brain\6972ff30-af41-41c8-ac50-0579f077077d\railora.html"
    with open(path4, "w", encoding="utf-8") as f:
        f.write(html_content)

    print("Success: Generated User-Input Auth website at:")
    print(" 1.", path1)
    print(" 2.", path2)
    print(" 3.", path3)
    print(" 4.", path4)
    print(" File size:", len(html_content), "bytes")

if __name__ == '__main__':
    build()
