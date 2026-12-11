import os
os.environ["OTEL_SDK_DISABLED"] = "true"
os.environ["CREWAI_TRACING_ENABLED"] = "false"
os.environ["CREWAI_DISABLE_VERSION_CHECK"] = "true"

from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from src.tools import get_weather_forecast, analyze_soil_metrics

load_dotenv()

def run_cropmate_crew(inputs: dict) -> str:
    # Initialize Gemini LLM inside the function so app.py loads instantly
    gemini_llm = LLM(
        model="gemini/gemini-2.5-flash",
        api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0.3
    )

    # 1. Define Agents
    soil_agronomist = Agent(
        role="Senior Soil & Agronomy Specialist",
        goal="Analyze soil NPK, pH, and regional conditions to recommend the top 3 suitable crops and exact fertilizer dosages.",
        backstory=(
            "You are an experienced agricultural scientist specializing in Indian soil health, "
            "nutrient management, and sustainable crop selection. You always verify nutrient thresholds "
            "using your Soil Nutrient & pH Analyzer Tool before recommending fertilizers."
        ),
        tools=[analyze_soil_metrics],
        llm=gemini_llm,
        verbose=True,
        allow_delegation=False
    )

    meteorologist = Agent(
        role="Agro-Meteorologist",
        goal="Analyze live regional weather forecasts and identify weather-related risks for farming operations.",
        backstory=(
            "You are a precision agriculture meteorologist who translates 5-day temperature and rainfall "
            "forecasts into practical field advisories—warning farmers when not to spray fertilizers "
            "before heavy rain or when to irrigate during dry spells."
        ),
        tools=[get_weather_forecast],
        llm=gemini_llm,
        verbose=True,
        allow_delegation=False
    )

    extension_advisor = Agent(
        role="Lead Farm Extension Advisor",
        goal="Synthesize soil diagnostics, crop choices, fertilizer plans, and weather alerts into a clear 7-day action plan.",
        backstory=(
            "You bridge the gap between agricultural research and local farmers. You write structured, "
            "easy-to-follow advisory reports with clear tables, dosage quantities (Urea, DAP, MOP), "
            "and weather-adjusted schedules."
        ),
        llm=gemini_llm,
        verbose=True,
        allow_delegation=False
    )

    # 2. Define Tasks
    soil_task = Task(
        description=(
            "Analyze the farm parameters for {region} during the {season} season:\n"
            "- Soil Type: {soil_type}\n"
            "- Nitrogen (N): {nitrogen} kg/ha, Phosphorus (P): {phosphorus} kg/ha, Potassium (K): {potassium} kg/ha\n"
            "- Soil pH: {ph}\n"
            "Use the Soil Nutrient & pH Analyzer Tool to classify soil health. Then recommend the top 3 crops "
            "suited for this region and season, along with specific NPK and commercial fertilizer (Urea/DAP/MOP) adjustments."
        ),
        expected_output="A detailed soil health diagnostic, top 3 recommended crops with justification, and a fertilizer dosage breakdown.",
        agent=soil_agronomist
    )

    weather_task = Task(
        description=(
            "Fetch the live 5-day weather forecast for {region} using the Live Regional Weather Tool. "
            "Evaluate temperature extremes, rainfall probability, and moisture conditions. Identify specific "
            "risks or ideal windows for sowing, irrigation, and fertilizer application."
        ),
        expected_output="A 5-day weather summary with concrete farming precautions and timing recommendations.",
        agent=meteorologist
    )

    advisory_task = Task(
        description=(
            "Combine the agronomist's crop/fertilizer report and the meteorologist's weather forecast for {region} "
            "into a final, structured 'CropMate AI Farmer Advisory Report'. Include:\n"
            "1. Executive Summary & Soil Health Scorecard\n"
            "2. Recommended Crops Comparison Table\n"
            "3. Fertilizer & Soil Amendment Plan\n"
            "4. Weather-Aware 7-Day Action Schedule (adjusted for upcoming rain or heat)."
        ),
        expected_output="A comprehensive, well-formatted Markdown advisory report ready for a farmer.",
        agent=extension_advisor,
        context=[soil_task, weather_task]
    )

    # 3. Assemble and Kickoff Crew
    cropmate_crew = Crew(
        agents=[soil_agronomist, meteorologist, extension_advisor],
        tasks=[soil_task, weather_task, advisory_task],
        process=Process.sequential,
        verbose=True
    )

    result = cropmate_crew.kickoff(inputs=inputs)
    return str(result)