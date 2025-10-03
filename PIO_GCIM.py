import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
from streamlit.components.v1 import html

# App Title
st.set_page_config(layout="wide")
st.title("🤖 Agentic-AI Powered Market Planning Hub")


##############################################################################

# def apply_button_hover_active():
#     st.markdown(f"""
#         <style>
#         /* Default Button */
#         .stButton > button {{
#             background-color: white !important;
#             color: black !important;
#             border: 2px solid #ccc !important;
#             border-radius: 6px !important;
#             padding: 10px 16px !important;
#             font-weight: 500 !important;
#             transition: all 0.3s ease !important;
#         }}

#         /* Hover Effect */
#         .stButton > button:hover {{
#             background-color: #007BFF !important;  /* Blue */
#             color: white !important;
#             border-color: #007BFF !important;
#             transform: translateY(-2px) !important; /* subtle lift */
#             box-shadow: 0 4px 8px rgba(0,0,0,0.2) !important;
#         }}

#         /* Active / Clicked */
#         .stButton > button:focus,
#         .stButton > button:active {{
#             background-color: #28a745 !important;  /* Green */
#             color: white !important;
#             border-color: #28a745 !important;
#             box-shadow: 0 0 0 3px rgba(40, 167, 69, 0.3) !important;
#         }}
#         </style>
#     """, unsafe_allow_html=True)

# def apply_button_hover_active():
#     st.markdown(f"""
#         <style>
#         /* Default Button */
#         .stButton > button {{
#             background-color: white !important;
#             color: black !important;
#             border: 2px solid #ccc !important;
#             border-radius: 6px !important;
#             padding: 10px 16px !important;
#             font-weight: 500 !important;
#             transition: all 0.3s ease !important;
#         }}

#         /* Hover Effect */
#         .stButton > button:hover {{
#             background-color: #141E51 !important;  /* Deep Blue */
#             color: white !important;
#             border-color: #141E51 !important;
#             transform: translateY(-2px) !important; /* subtle lift */
#             box-shadow: 0 4px 8px rgba(0,0,0,0.2) !important;
#         }}

#         /* Active / Clicked State */
#         .stButton > button:focus,
#         .stButton > button:active {{
#             background-color: #ff6b2e !important;  /* Orange */
#             color: #141E51 !important;  /* Deep Blue text */
#             border-color: #ff6b2e !important;
#             box-shadow: 0 0 0 3px rgba(20, 30, 81, 0.5) !important; /* Glow in Deep Blue */
#         }}
#         </style>
#     """, unsafe_allow_html=True)

def apply_button_hover_active():
    st.markdown(f"""
        <style>
        /* Default Button */
        .stButton > button {{
            background-color: white !important;
            color: black !important;
            border: 2px solid #ccc !important;
            border-radius: 6px !important;
            padding: 10px 16px !important;
            font-weight: 500 !important;
            transition: all 0.2s ease !important;
        }}

        /* Hover Effect */
        .stButton > button:hover {{
            background-color: #141E51 !important;  /* Deep Blue */
            color: white !important;
            border-color: #141E51 !important;
            transform: translateY(-2px) scale(1.02) !important; /* lifted & slightly bigger */
            box-shadow: 0 4px 8px rgba(0,0,0,0.2) !important;
        }}

        /* Active / Clicked State */
        .stButton > button:focus,
        .stButton > button:active {{
            background-color: #ff6b2e !important;  /* Orange */
            color: #141E51 !important;  /* Deep Blue text */
            border-color: #ff6b2e !important;
            transform: translateY(2px) scale(0.97) !important; /* pressed in & slightly smaller */
            box-shadow: 0 2px 4px rgba(20, 30, 81, 0.3) !important; /* smaller shadow */
            outline: none !important;
        }}
        </style>
    """, unsafe_allow_html=True)


import os
import base64
def get_base64_image(image_path):
    """Convert image to base64 for embedding in HTML"""
    try:
        if os.path.exists(image_path):
            with open(image_path, "rb") as img_file:
                return base64.b64encode(img_file.read()).decode()
        else:
            st.warning(f"Logo file not found at: {image_path}")
            return None
    except Exception as e:
        st.error(f"Error loading image: {e}")
        return None

def display_logo():
    """Display logo in top-left corner"""
    logo_path = "img/logo.png"
    logo_base64 = get_base64_image(logo_path)
    
    if logo_base64:
        st.markdown(
            f"""
            <style>
            .logo-container {{
                position: fixed !important;
                top: 70px !important;
                left: 20px !important;
                z-index: 9999 !important;
                background: transparent !important;   /* fully clear */
                padding: 8px !important;
                border-radius: 8px !important;
                box-shadow: none !important;          /* remove shadow */
                backdrop-filter: none !important;     /* no blur effect */
                border: none !important;              /* remove border */
                transform: translateZ(0) !important;
                will-change: transform !important;
            }}
            .logo-container img {{
                display: block !important;
                max-width: 80px !important;
                height: auto !important;
            }}
            # /* Override Streamlit's default styles */
            # .main > div {{
            #     padding-top: 1rem !important;
            # }}
            </style>
            <div class="logo-container">
                <img src="data:image/png;base64,{logo_base64}" width="80" alt="Logo">
            </div>
            """,
            unsafe_allow_html=True
        )

##logo -param
def get_base64_image(image_path):
    """Convert image to base64 for embedding in HTML"""
    try:
        if os.path.exists(image_path):
            with open(image_path, "rb") as img_file:
                return base64.b64encode(img_file.read()).decode()
        else:
            st.warning(f"Logo file not found at: {image_path}")
            return None
    except Exception as e:
        st.error(f"Error loading image: {e}")
        return None

def display_logo(
    logo_path="img/logo.png",
    position="top-left",
    top=70,
    left=20,
    right=None,
    bottom=None,
    width=80,
    height="auto",
    z_index=9999,
    background="rgba(255, 255, 255, 0.95)",
    padding=8,
    border_radius=8,
    shadow="0 4px 12px rgba(0,0,0,0.15)",
    blur=True,
    border="1px solid rgba(255,255,255,0.2)",
    custom_css="",
    container_id="logo-container"
):
    """
    Display logo with flexible positioning and styling options
    
    Parameters:
    -----------
    logo_path : str
        Path to the logo image file
    position : str
        Predefined positions: "top-left", "top-right", "bottom-left", "bottom-right", "center-top", "center-bottom", "custom"
    top, left, right, bottom : int or None
        Custom positioning values in pixels (used with position="custom")
    width : int
        Logo width in pixels
    height : str or int
        Logo height ("auto" for automatic or pixels)
    z_index : int
        CSS z-index value
    background : str
        CSS background color/gradient
    padding : int
        Padding around logo in pixels
    border_radius : int
        Border radius in pixels
    shadow : str
        CSS box-shadow value
    blur : bool
        Enable backdrop filter blur
    border : str
        CSS border value
    custom_css : str
        Additional custom CSS for the container
    container_id : str
        Unique ID for the logo container
    """
    
    logo_base64 = get_base64_image(logo_path)
    
    if not logo_base64:
        return
    
    # Predefined position mappings
    position_styles = {
        "top-left": f"top: {top}px !important; left: {left}px !important;",
        "top-right": f"top: {top}px !important; right: {right if right is not None else 20}px !important;",
        "bottom-left": f"bottom: {bottom if bottom is not None else 20}px !important; left: {left}px !important;",
        "bottom-right": f"bottom: {bottom if bottom is not None else 20}px !important; right: {right if right is not None else 20}px !important;",
        "center-top": f"top: {top}px !important; left: 50% !important; transform: translateX(-50%) translateZ(0) !important;",
        "center-bottom": f"bottom: {bottom if bottom is not None else 20}px !important; left: 50% !important; transform: translateX(-50%) translateZ(0) !important;",
        "custom": f"top: {top}px !important; left: {left}px !important; right: {right}px !important; bottom: {bottom}px !important;" if all(v is not None for v in [top, left, right, bottom]) else f"top: {top if top is not None else 'auto'}{'px' if top is not None else ''} !important; left: {left if left is not None else 'auto'}{'px' if left is not None else ''} !important; right: {right if right is not None else 'auto'}{'px' if right is not None else ''} !important; bottom: {bottom if bottom is not None else 'auto'}{'px' if bottom is not None else ''} !important;"
    }
    
    # Get position style
    pos_style = position_styles.get(position, position_styles["top-left"])
    
    # Backdrop filter
    backdrop_filter = "backdrop-filter: blur(10px) !important;" if blur else ""
    
    # Height handling
    height_value = f"{height}px" if isinstance(height, int) else height
    
    st.markdown(
        f"""
        <style>
        .{container_id} {{
            position: fixed !important;
            {pos_style}
            z-index: {z_index} !important;
            background: {background} !important;
            padding: {padding}px !important;
            border-radius: {border_radius}px !important;
            box-shadow: {shadow} !important;
            {backdrop_filter}
            border: {border} !important;
            will-change: transform !important;
            {custom_css}
        }}
        .{container_id} img {{
            display: block !important;
            max-width: {width}px !important;
            height: {height_value} !important;
            object-fit: contain !important;
        }}
        # /* Override Streamlit's default styles */     
        # .main > div {{
        #     padding-top: 1rem !important;
        # }}
        </style>
        <div class="{container_id}">
            <img src="data:image/png;base64,{logo_base64}" width="{width}" alt="Logo">
        </div>
        """,
        unsafe_allow_html=True
    )


##
# display_logo()
display_logo(
    logo_path="img/logo_white.jpg",
    position="bottom-right",
    top=70,
    left=20,
    right=None,
    bottom=None,
    width=120,
    height="auto",
    z_index=9999,
    background="rgba(255, 255, 255, 0.95)",
    padding=8,
    border_radius=8,
    shadow="0 4px 12px rgba(0,0,0,0.15)",
    blur=True,
    border="1px solid rgba(255,255,255,0.2)",
    custom_css="",
    container_id="logo-container"
)
apply_button_hover_active()

#############################################################################
# Workflow steps
workflow_steps = [
    "📊 All India EV Market Segmentation",
    "📈 Bajaj Chetak Market Segmentation",
    "⚡ Competitive Analysis",
    "👥 Buyer Personas",
    "🛒 Buyer Journey Optimization",
    "📸 Marketing Campaign ROI"
]

# Initialize session state for selected step
if "selected_step" not in st.session_state:
    st.session_state.selected_step = None


cols = st.columns(len(workflow_steps))
for idx, (col, step) in enumerate(zip(cols, workflow_steps)):
    with col:
        if st.button(step, key=f"step_{idx}"):
            st.session_state.selected_step = idx

# Render graphs and insights for the selected step
if st.session_state.selected_step is not None:
    step_idx = st.session_state.selected_step
    step_title = workflow_steps[step_idx]
    st.markdown(f"## 🔥 {step_title} Insights")

    # --- 1️⃣ Market Sizing & Segmentation ---
    if step_idx == 0:

        with st.expander("**📥 Data Aggregator Agent**"):
            
            
            st.markdown(
                        "<h3 style='font-weight:bold; color:#1f77b4;'>📥 Data Aggregator Agent</h3>",unsafe_allow_html=True)
            st.write("""
            **Role:** Collects EV registration, demographic, and income data continuously.  
            **Inputs:** VAHAN, Census Data, Social Media Trends.  
            **Outputs:** Clean, structured datasets for segmentation and forecasting.
            """)
        # 📸 Show the data sources table image
            st.image("Datasources_1.png", width=400)
            st.markdown("<p style='text-align:center; font-size:14px; color:grey;'></p>",unsafe_allow_html=True)
            # Button to display architecture diagram
            if st.button("🔍 View Architecture", key="aggregator_arch"):
                st.markdown("### 🏗️ Data Aggregator Architecture")
                
                mermaid_code = """
                <div class="mermaid">
                flowchart TD
                    A[🌐 Data Sources] --> B1[📥 API Puller]
                    A --> B2[🕸️ Web Scraper]
                    A --> B3[📂 Database Sync]
                    B1 & B2 & B3 --> C[🔄 ETL Processor]
                    C --> D1[🧹 Data Cleaner]
                    C --> D2[📐 Standardizer]
                    C --> D3[📦 Schema Mapper]
                    D1 & D2 & D3 --> E[🎯 Unified Dataset]
                    E --> F1[📊 Segmentation Engine Agent]
                    E --> F2[📈 Market Size Forecaster Agent]
                    E --> F3[📋 Leadership Dashboards]
                </div>
                <script type="module">
                import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs';
                mermaid.initialize({ startOnLoad: true });
                </script>
                """
                html(mermaid_code, height=500)

        with st.expander("🧮 **Segmentation Engine Agent**"):
            st.write("""
            **Role:** Clusters markets into segments using K-Means/K-Modes dynamically.  
            **Inputs:** Aggregated datasets from Data Aggregator Agent.  
            **Outputs:** Updated market segments with real-time recalibration.  
            """)
            # Button to trigger chart display
            if st.button("🚀 Generate Segments"):
                st.success("Segments created successfully!")
           
                #Display the saved image of the bar chart
                st.image("1. Total Mkt size.png", caption="EV-2wheeler Market Segmentation", width=700)


        with st.expander("📈 **Market Size Forecaster Agent**"):
            st.write("""
            **Role:** Predicts demand for EVs by region (monthly, quarterly, yearly).  
            **Inputs:** Historic sales, market trends.  
            **Outputs:** Demand forecasts at state, city, and pin-code levels.  
            """)



    # --- 2️⃣ Classify Bajaj Chetak Customers ---
    elif step_idx == 1:
 
        with st.expander("🔄 **Customer Classifier Agent**"):

            st.write("""
            **Role:** Auto-classifies Bajaj Chetak customers into EV market segments.  
            **Inputs:** Bajaj CRM data, derived EV market segments.  
            **Outputs:** Real-time segment mapping and market share tracking.  
            """)
        
            if st.button("📊 India Vs Bajaj Market size"):
            
                # Side by side columns (equal width)
                col1, col2 = st.columns(2)
            
                with col1:
                    st.subheader("India EV Market Segments")
                    st.image("1. Total Mkt size.png", use_container_width=True)
            
                with col2:
                    st.subheader("Bajaj Chetak Segments")
                    st.image("2. Chetak_Segment.png", use_container_width=True)

            if st.button("📊 Telangana Tier-1 City Drill Down"):
            
                # Side by side columns (equal width)
                col1, col2 = st.columns(2)
            
                with col1:
                    st.subheader("Overall EV Market Segments (Rs. 8lacs)")
                    st.image("1. Telangana_Tier1_Mkt_size.png", use_container_width=True)
            
                with col2:
                    st.subheader("Bajaj Chetak Segments (Rs. 1.9lacs)")
                    st.image("2. Telangana_Chetak_Segment.png", use_container_width=True)


            # # Step 2 Drill Down (always visible)
            # st.subheader("📍 Telangana Tier-1 Drill Down")
            # #st.write("Delivery & Commercial Users are dominant. Bajaj EV share: **7 out of 12 customers**")

    # --- 3️⃣ Competitive Analysis ---
    elif step_idx == 2:
 
        with st.expander("🔍 **SWOT Analyzer**"):
            st.write("""
            **Role:** Continuously monitors competitor activity to update SWOT dashboards.  
            **Inputs:** Competitor pricing, dealer expansion, campaign data.  
            **Outputs:** Real-time SWOT visualizations for leadership.  
            * wherever market data is not available for competitors, we will run a survey market research style 
            """)
            if st.button("📊 Datasources"):
                # 📸 Show the data sources table image
                st.image("Datasources_3.png", width=400)
                st.markdown("<p style='text-align:center; font-size:14px; color:grey;'></p>",unsafe_allow_html=True)

            if st.button("📊 Compute Intensity Index"):    
                # Existing graphs
                st.subheader("Factors used (validated through SME workshops)")
                st.image("Factors.png", width=600)
                st.write("""
                * Intensity Index is computed by weighing the 5 factors, summing them and normalizing the resulting value. It indicates how aggressive each brand is in the region,
                """)
            if st.button("📊 Telangana -Tier1 city : Intensity Index"):    
                # Existing graphs
                st.subheader("Intensity Index of Competitors")
                st.image("4. Intensity_index.png", width=600)
            
            if st.button("📊 SWOT Analysis"):    
                # Existing graphs
                st.subheader("SWOT Analysis")
                st.image("5. SWOT.png", width=1200)


    # --- 4️⃣ Buyer Personas ---
    elif step_idx == 3:

        with st.expander("🧑‍💻 **Persona Refiner Agent**"):
            st.write("""
            **Role:** Dynamically updates buyer personas with new demographic and behavioral data.  
            **Inputs:** CRM, app usage, social media insights.  
            **Outputs:** Refined personas for targeted marketing campaigns.  
            """)
            if st.button("📊 Datasources"):
                # 📸 Show the data sources table image
                st.image("Datasources_4.png", width=400)
                st.markdown("<p style='text-align:center; font-size:14px; color:grey;'></p>",unsafe_allow_html=True)
            if st.button("📊 Derive Personas"):
            # Existing graphs
                df_personas = pd.read_csv("EV_2Wheeler_Karnataka_Tier1_Personas.csv")
                selected_fields = df_personas[['Age_Group', 'Gender', 'Income_Group', 'Profession', 'Family_Status', 'Lifestyle_Fit','Purchase_Motivation', 'Price_Sensitivity', 'Finance_Preference']]
                st.dataframe(selected_fields.head(10))
                
                st.subheader("Customer Personas in Telangana Region")
                st.image("4. Personas.png", width=800)
                st.markdown("<p style='text-align:center; font-size:14px; color:grey;'></p>",unsafe_allow_html=True)
            if st.button("📊 Feature Heatmaps"):   
                st.subheader("Channel Preferences Heatmap")
                st.image("4. channel heatmap.png", width=800)
                st.write("""
                * Similar heat maps can be created for other features such as city tier, financial profile etc. 
                """)
                st.markdown("<p style='text-align:center; font-size:14px; color:grey;'></p>",unsafe_allow_html=True)

    # --- 5️⃣ Buyer Journey Optimization ---
    elif step_idx == 4:
#        st.markdown("### 🧠 Embedded AI Agents")
        with st.expander("📍 **Journey Orchestrator Agent**"):
            st.write("""
            **Role:** Maps buyer journeys in real time to identify drop-offs.  
            **Inputs:** Multi-channel touchpoint data (website, app, dealership).  
            **Outputs:** Optimized journey flows for better CX.  
            """)

            if st.button("📊 Datasources"):
                # 📸 Show the data sources table image
                st.image("Datasources_5.png", width=400)
                st.markdown("<p style='text-align:center; font-size:14px; color:grey;'></p>",unsafe_allow_html=True)
            if st.button("📊 Plot Customer Journey"):
                # Existing graphs
                df_journeys = pd.read_csv("EV_2Wheeler_Karnataka_Tier1_Customer_Journeys.csv")
                le = LabelEncoder()
                df_journeys['Persona_Code'] = le.fit_transform(df_journeys['Persona_Name'])
                colorscale = [[0.0, '#1f77b4'], [0.33, '#2ca02c'], [0.66, '#ff7f0e'], [1.0, '#9467bd']]
                fig_journey = px.parallel_categories(
                    df_journeys,
                    dimensions=['Awareness_Channel', 'Consideration_Action', 'Evaluation_Activity', 'Decision_Status'],
                color='Persona_Code',
                color_continuous_scale=colorscale,
                title="Buyer Journey Paths by Persona (Fixed Colors)"
        )
                st.plotly_chart(fig_journey)
                st.markdown("### Persona Legend")
                for code, name in enumerate(le.classes_):
                    st.markdown(f"**{code}: {name}**")
        with st.expander("📍 **Propensity Scorer Agent**"):
            st.write("""
            **Role:** Realtime identification of "ready to buy" customers.  
            **Inputs:** Journey stage transitions (Awareness → Consideration), Touchpoint activity (clicks, test rides, dealer visits), Persona attributes (age group, income, lifestyle fit).  
            **Outputs:** Triggers actions at various stages of the journey for High propensity buyers.  
            """)
            if st.button("📊 High Propensity Analysis"):
                st.header("📈 High Propensity Buyer Analysis")
                st.markdown("""
                🎯 This dashboard shows insights about the **Top 20% high propensity customers** predicted by the Propensity Scorer Agent.
                Explore **personas, journey stages, and channel preferences** to design targeted interventions.
                """)
            
                # Load data
                df = pd.read_csv("Top_20.csv")
            
                # Drop redundant columns if present
                if "Decision_Touchpoints" in df.columns:
                    df = df.drop(columns=["Decision_Touchpoints"])
            
                # # Filter top 20% customers
                # Top_20 = df[df['Propensity_Score'] >= df['Propensity_Score'].quantile(0.8)].copy()

                persona_map = {
                    0: "Cost-Savvy Delivery Riders",
                    1: "Green Conscious Logistic Supervisors",
                    2: "Style-Driven Urban Millennials",
                    3: "Tech-Oriented Urban Professionals"
                }
                df['Persona_Name'] = df['Persona_Name'].map(persona_map)

                #st.dataframe(df)

                #st.success(f"Top 20% Customers: {len(top_20_df)} out of {len(df)}")
            
                # 📊 1. Persona Distribution
                st.subheader("👥 Persona Breakdown (Top 20%)")
                
                
                # 📊 Persona Donut Chart
                persona_chart = px.pie(
                    df,
                    names="Persona_Name",
                    title="Top 20% Buyers by Persona",
                    hole=0.4,
                    color_discrete_sequence=px.colors.qualitative.Vivid
                )
                st.plotly_chart(persona_chart)

            
                # 📈 2. Journey Stage Engagement
                st.subheader("🛣️ Avg Touchpoints per Stage (Top 20%)")
                stage_cols = ['Awareness_Touchpoints', 'Consideration_Touchpoints', 'Evaluation_Touchpoints']
                stage_means = df[stage_cols].mean().reset_index()
                stage_means.columns = ['Stage', 'Avg_Touchpoints']
                heatmap = px.bar(stage_means, x='Stage', y='Avg_Touchpoints',
                                 color='Avg_Touchpoints', color_continuous_scale="Blues",
                                 title="Average Touchpoints per Stage")
                st.plotly_chart(heatmap)
            
                # 📍 3. Channel Preference (if available)
                if "Preferred_Channel" in df.columns:
                    st.subheader("📢 Preferred Marketing Channels (Top 20%)")
                    channel_counts = df['Preferred_Channel'].value_counts().reset_index()
                    channel_chart = px.bar(channel_counts, x='index', y='Preferred_Channel',
                                           labels={'index': 'Channel', 'Preferred_Channel': 'Customer Count'},
                                           title="Channel Preference - Top 20%")
                    st.plotly_chart(channel_chart)
            
                # 📥 4. Top 10 Buyers Table
                st.subheader("🏆 Top 10 High Propensity Buyers")
                st.dataframe(df[['Customer_ID', 'Persona_Name', 'Propensity_Score']]
                             .sort_values(by="Propensity_Score", ascending=False).head(10))
            
                # 📥 Download Button
                csv = df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="📥 Download Top 20% Buyers (CSV)",
                    data=csv,
                    file_name='top_20_percent_buyers.csv',
                    mime='text/csv'
                )


        with st.expander("📢 **CX Nudge Agent**"):
                st.write("""
                **Role:** Triggers automated nudges (WhatsApp, emails, dealer calls) to re-engage customers.  
                **Inputs:** Journey analytics, propensity predictions.  
                **Outputs:** Personalized engagement that reduces drop-offs.  
                """)
                # 📸 Show the data sources table image
                st.image("CX nudge.png", width=600)
                st.markdown("<p style='text-align:center; font-size:14px; color:grey;'></p>",unsafe_allow_html=True)

    # Campaign ROI            
    elif step_idx == 5:
        with st.expander("🧑‍💻 **Campaign ROI**"):
            st.write("""
            **Plots heatmap of campaign ROI by different channels**
            """)
            
            # 📸 Show the data sources table image
            st.image("ROI.png", width=900)
            st.markdown("<p style='text-align:center; font-size:14px; color:grey;'></p>",unsafe_allow_html=True)

    # Back button
    if st.button("🔙 Back to Workflow"):
        st.session_state.selected_step = None
