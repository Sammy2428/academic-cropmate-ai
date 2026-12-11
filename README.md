# 🌱 CropMate AI: Multi-Agent Agricultural Advisory System

**CropMate AI** is an Agentic AI decision-support application built with **CrewAI**, **Google Gemini**, and **Streamlit**. It orchestrates three specialized autonomous agents in a sequential workflow to deliver soil diagnostics, crop recommendations, commercial fertilizer dosages, and live weather-aware farming schedules.

---

## 🏗️ Multi-Agent Architecture

```text
[User Inputs: District/City, Season, Soil Type, NPK, pH]
                          │
                          ▼
┌───────────────────────────────────────────────────┐
│ 1. Senior Soil & Agronomy Specialist              │ ──► Soil Nutrient & pH Analyzer Tool
└─────────────────────────┬─────────────────────────┘
                          │ (Passes crop shortlist & fertilizer plan)
                          ▼
┌───────────────────────────────────────────────────┐
│ 2. Agro-Meteorologist                             │ ──► Live Regional Weather Tool (Open-Meteo)
└─────────────────────────┬─────────────────────────┘
                          │ (Passes 5-day forecast & weather risks)
                          ▼
┌───────────────────────────────────────────────────┐
│ 3. Lead Farm Extension Advisor                    │ ──► Synthesizes final farmer advisory
└─────────────────────────┬─────────────────────────┘
                          │
                          ▼
        [Downloadable 7-Day Advisory Report]
