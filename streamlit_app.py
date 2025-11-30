import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title='Chemistry Fundamental Laws',
    page_icon='⚗️',
    layout='wide'
)

@st.cache_data
def get_chemistry_constants():
    """Load chemistry constants from CSV file."""
    DATA_FILENAME = Path(__file__).parent/'data/chemistry_constants.csv'
    constants_df = pd.read_csv(DATA_FILENAME)
    return constants_df

constants_df = get_chemistry_constants()

# Sidebar navigation
st.sidebar.title("⚗️ Chemistry Lessons")
lesson_choice = st.sidebar.radio(
    "Choose a topic:",
    [
        "📚 Introduction",
        "🔢 Fundamental Constants",
        "⚖️ Conservation of Mass",
        "📊 Definite Proportions",
        "🔄 Multiple Proportions",
        "💨 Ideal Gas Law",
        "🌡️ Combined Gas Law",
        "🧪 Stoichiometry",
        "🎯 Practice Problems"
    ]
)

# Main content
if lesson_choice == "📚 Introduction":
    st.title("⚗️ Fundamental Numbers and Laws in Chemistry")
    st.markdown("---")
    
    st.markdown("""
    ## Welcome to Chemistry Fundamentals!
    
    This interactive lesson covers the essential **fundamental numbers** and **laws** that form the foundation 
    of chemistry problem-solving. Understanding these concepts is crucial for success in chemistry.
    
    ### What You'll Learn:
    
    #### 🔢 Fundamental Constants
    - Avogadro's Number
    - Gas Constant (R)
    - Planck's Constant
    - Speed of Light
    - And more...
    
    #### ⚖️ Fundamental Laws
    1. **Law of Conservation of Mass** - Matter cannot be created or destroyed
    2. **Law of Definite Proportions** - Compounds have fixed composition ratios
    3. **Law of Multiple Proportions** - Elements combine in small whole number ratios
    4. **Ideal Gas Law** - PV = nRT
    5. **Combined Gas Law** - Relating P, V, and T
    6. **Stoichiometry** - Quantitative relationships in chemical reactions
    
    ### How to Use This App:
    - Use the **sidebar** to navigate between topics
    - Each section includes **theory**, **examples**, and **interactive calculators**
    - Try the **practice problems** to test your understanding
    
    ---
    
    ### Why These Laws Matter:
    
    These fundamental laws and constants allow chemists to:
    - Predict reaction outcomes
    - Calculate quantities of reactants and products
    - Understand gas behavior
    - Convert between different units
    - Design experiments and industrial processes
    
    **Ready to begin?** Select a topic from the sidebar! 👈
    """)

elif lesson_choice == "🔢 Fundamental Constants":
    st.title("🔢 Fundamental Constants in Chemistry")
    st.markdown("---")
    
    st.markdown("""
    ## What are Fundamental Constants?
    
    Fundamental constants are fixed values that appear repeatedly in chemical calculations. 
    Memorizing these values and understanding their applications is essential for solving chemistry problems.
    """)
    
    st.subheader("📋 Table of Important Constants")
    st.dataframe(constants_df, use_container_width=True, hide_index=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🌟 Avogadro's Number (Nₐ)")
        st.markdown("""
        **Value:** 6.022 × 10²³ mol⁻¹
        
        **Definition:** The number of particles (atoms, molecules, ions) in one mole of a substance.
        
        **Applications:**
        - Converting between moles and number of particles
        - Understanding molecular-scale quantities
        - Stoichiometric calculations
        
        **Example:**
        How many molecules are in 2.5 moles of water?
        
        ```
        Number = moles × Nₐ
        Number = 2.5 mol × 6.022 × 10²³ mol⁻¹
        Number = 1.506 × 10²⁴ molecules
        ```
        """)
        
        st.info("💡 **Memory Tip:** Think of Avogadro's number as the 'chemist's dozen' - just like 12 items make a dozen, 6.022 × 10²³ particles make a mole!")
    
    with col2:
        st.subheader("🌡️ Gas Constant (R)")
        st.markdown("""
        **Values:** 
        - 8.314 J/(mol·K)
        - 0.08206 L·atm/(mol·K)
        
        **Definition:** The constant relating energy, temperature, and amount of substance in gas laws.
        
        **Applications:**
        - Ideal Gas Law (PV = nRT)
        - Thermodynamic calculations
        - Energy calculations
        
        **Example:**
        Calculate pressure of 2 moles of gas at 300K in 10L container:
        
        ```
        PV = nRT
        P = nRT/V
        P = (2 mol)(0.08206 L·atm/(mol·K))(300 K) / 10 L
        P = 4.92 atm
        ```
        """)
        
        st.info("💡 **Memory Tip:** Use R = 0.08206 when working with L and atm, use R = 8.314 for SI units!")
    
    st.markdown("---")
    
    st.subheader("🧮 Interactive Calculator: Moles ↔ Particles")
    
    calc_col1, calc_col2 = st.columns(2)
    
    with calc_col1:
        st.markdown("**Moles to Particles**")
        moles_input = st.number_input("Enter number of moles:", min_value=0.0, value=1.0, step=0.1, key="moles")
        particles = moles_input * 6.02214076e23
        st.success(f"**{moles_input} moles = {particles:.4e} particles**")
    
    with calc_col2:
        st.markdown("**Particles to Moles**")
        particles_input = st.number_input("Enter number of particles:", min_value=0.0, value=6.022e23, step=1e23, format="%.3e", key="particles")
        moles = particles_input / 6.02214076e23
        st.success(f"**{particles_input:.4e} particles = {moles:.6f} moles**")

elif lesson_choice == "⚖️ Conservation of Mass":
    st.title("⚖️ Law of Conservation of Mass")
    st.markdown("---")
    
    st.markdown("""
    ## The Law
    
    > **"In a chemical reaction, mass is neither created nor destroyed."**
    > 
    > — Antoine Lavoisier (1789)
    
    This means: **Mass of Reactants = Mass of Products**
    """)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📖 Explanation")
        st.markdown("""
        The Law of Conservation of Mass states that the total mass of substances before a chemical reaction 
        equals the total mass after the reaction. Atoms are rearranged but not created or destroyed.
        
        ### Key Points:
        - ✅ Atoms are conserved in chemical reactions
        - ✅ Total mass remains constant
        - ✅ Applies to closed systems
        - ✅ Foundation for balancing chemical equations
        
        ### Mathematical Expression:
        ```
        Σ(mass of reactants) = Σ(mass of products)
        ```
        """)
    
    with col2:
        st.subheader("🎯 Example")
        st.markdown("""
        **Reaction:**
        ```
        2H₂ + O₂ → 2H₂O
        ```
        
        **Masses:**
        - H₂: 2 × 2g = 4g
        - O₂: 1 × 32g = 32g
        - **Total: 36g**
        
        **Products:**
        - H₂O: 2 × 18g = 36g
        - **Total: 36g**
        
        ✅ Mass conserved!
        """)
    
    st.markdown("---")
    
    st.subheader("🧮 Interactive Calculator")
    st.markdown("**Balance the mass equation:**")
    
    calc_col1, calc_col2, calc_col3 = st.columns(3)
    
    with calc_col1:
        st.markdown("**Reactants**")
        reactant1 = st.number_input("Mass of Reactant 1 (g):", min_value=0.0, value=10.0, step=0.1)
        reactant2 = st.number_input("Mass of Reactant 2 (g):", min_value=0.0, value=5.0, step=0.1)
        total_reactants = reactant1 + reactant2
        st.info(f"**Total Reactants: {total_reactants:.2f} g**")
    
    with calc_col2:
        st.markdown("**Products**")
        product1 = st.number_input("Mass of Product 1 (g):", min_value=0.0, value=12.0, step=0.1)
        product2 = st.number_input("Mass of Product 2 (g):", min_value=0.0, value=0.0, step=0.1)
        total_products = product1 + product2
        st.info(f"**Total Products: {total_products:.2f} g**")
    
    with calc_col3:
        st.markdown("**Result**")
        st.write("")
        st.write("")
        difference = abs(total_reactants - total_products)
        if difference < 0.01:
            st.success(f"✅ **Mass Conserved!**\n\nReactants = Products\n{total_reactants:.2f} g = {total_products:.2f} g")
        else:
            st.error(f"❌ **Mass NOT Conserved**\n\nDifference: {difference:.2f} g\n\nMissing mass: {total_reactants - total_products:.2f} g")
    
    st.markdown("---")
    
    st.subheader("📊 Visual Demonstration")
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        name='Reactants',
        x=['Total Mass'],
        y=[total_reactants],
        marker_color='lightblue',
        text=[f'{total_reactants:.2f} g'],
        textposition='auto',
    ))
    
    fig.add_trace(go.Bar(
        name='Products',
        x=['Total Mass'],
        y=[total_products],
        marker_color='lightcoral',
        text=[f'{total_products:.2f} g'],
        textposition='auto',
    ))
    
    fig.update_layout(
        title='Mass Conservation Visualization',
        yaxis_title='Mass (g)',
        barmode='group',
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)

elif lesson_choice == "📊 Definite Proportions":
    st.title("📊 Law of Definite Proportions")
    st.markdown("---")
    
    st.markdown("""
    ## The Law
    
    > **"A chemical compound always contains the same elements in the same proportions by mass."**
    > 
    > — Joseph Proust (1799)
    
    Also known as the **Law of Constant Composition**.
    """)
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.subheader("📖 Explanation")
        st.markdown("""
        No matter where a pure compound comes from or how it's prepared, it always has the same 
        composition by mass. This is because compounds have fixed chemical formulas.
        
        ### Key Points:
        - ✅ Pure compounds have fixed composition
        - ✅ Mass ratios are constant
        - ✅ Independent of source or preparation method
        - ✅ Basis for chemical formulas
        
        ### Example: Water (H₂O)
        Water always contains:
        - **11.19% Hydrogen** by mass
        - **88.81% Oxygen** by mass
        
        Whether from a river, ocean, or laboratory, these percentages never change!
        """)
    
    with col2:
        st.subheader("🧪 Classic Example")
        st.markdown("""
        **Carbon Dioxide (CO₂)**
        
        Molecular mass:
        - C: 12.01 g/mol
        - O: 2 × 16.00 = 32.00 g/mol
        - Total: 44.01 g/mol
        
        **Mass percentages:**
        ```
        %C = (12.01/44.01) × 100
           = 27.29%
        
        %O = (32.00/44.01) × 100
           = 72.71%
        ```
        
        These ratios are **always** the same for pure CO₂!
        """)
    
    st.markdown("---")
    
    st.subheader("🧮 Interactive Calculator: Percent Composition")
    
    st.markdown("**Calculate the percent composition of a compound:**")
    
    compound_name = st.text_input("Compound name (optional):", value="Water (H₂O)")
    
    calc_col1, calc_col2 = st.columns(2)
    
    with calc_col1:
        st.markdown("**Element 1**")
        elem1_name = st.text_input("Element name:", value="Hydrogen", key="elem1")
        elem1_mass = st.number_input("Mass in compound (g):", min_value=0.0, value=2.016, step=0.001, key="mass1")
    
    with calc_col2:
        st.markdown("**Element 2**")
        elem2_name = st.text_input("Element name:", value="Oxygen", key="elem2")
        elem2_mass = st.number_input("Mass in compound (g):", min_value=0.0, value=16.00, step=0.001, key="mass2")
    
    total_mass = elem1_mass + elem2_mass
    percent1 = (elem1_mass / total_mass) * 100 if total_mass > 0 else 0
    percent2 = (elem2_mass / total_mass) * 100 if total_mass > 0 else 0
    
    st.markdown("---")
    
    result_col1, result_col2, result_col3 = st.columns(3)
    
    with result_col1:
        st.metric(label=f"% {elem1_name}", value=f"{percent1:.2f}%")
    
    with result_col2:
        st.metric(label=f"% {elem2_name}", value=f"{percent2:.2f}%")
    
    with result_col3:
        st.metric(label="Total Mass", value=f"{total_mass:.3f} g")
    
    st.markdown("---")
    
    st.subheader("📊 Composition Visualization")
    
    fig = go.Figure(data=[go.Pie(
        labels=[elem1_name, elem2_name],
        values=[percent1, percent2],
        hole=.3,
        marker_colors=['lightblue', 'lightcoral']
    )])
    
    fig.update_layout(
        title=f'Percent Composition of {compound_name}',
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.info(f"💡 **Key Insight:** No matter how much {compound_name} you have, the mass ratio of {elem1_name} to {elem2_name} is always {elem1_mass:.3f}:{elem2_mass:.3f} or {percent1:.2f}%:{percent2:.2f}%")

elif lesson_choice == "🔄 Multiple Proportions":
    st.title("🔄 Law of Multiple Proportions")
    st.markdown("---")
    
    st.markdown("""
    ## The Law
    
    > **"When two elements form more than one compound, the masses of one element that combine with a fixed mass of the other are in a ratio of small whole numbers."**
    > 
    > — John Dalton (1803)
    """)
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.subheader("📖 Explanation")
        st.markdown("""
        When two elements can form multiple compounds, the different amounts of one element that 
        combine with a fixed amount of the other element are in simple whole number ratios.
        
        ### Key Points:
        - ✅ Applies when elements form multiple compounds
        - ✅ Ratios are small whole numbers (1:2, 2:3, etc.)
        - ✅ Evidence for atomic theory
        - ✅ Explains why elements combine in specific ways
        
        ### Why This Matters:
        This law provided strong evidence for Dalton's atomic theory and showed that matter 
        is composed of discrete atoms that combine in specific ratios.
        """)
    
    with col2:
        st.subheader("🎯 Classic Example")
        st.markdown("""
        **Carbon and Oxygen**
        
        Form two compounds:
        
        **1. Carbon Monoxide (CO)**
        - 12 g C + 16 g O
        - Ratio: 12:16 = 3:4
        
        **2. Carbon Dioxide (CO₂)**
        - 12 g C + 32 g O
        - Ratio: 12:32 = 3:8
        
        **Comparing oxygen masses:**
        - For same mass of C (12g)
        - O in CO: 16 g
        - O in CO₂: 32 g
        - **Ratio: 16:32 = 1:2** ✅
        
        Simple whole number ratio!
        """)
    
    st.markdown("---")
    
    st.subheader("🧮 Interactive Calculator")
    st.markdown("**Compare two compounds with the same elements:**")
    
    st.markdown("**Compound 1**")
    comp1_col1, comp1_col2, comp1_col3 = st.columns(3)
    
    with comp1_col1:
        comp1_name = st.text_input("Name:", value="CO", key="comp1_name")
    with comp1_col2:
        comp1_elem1 = st.number_input("Mass of Element 1 (g):", value=12.0, step=0.1, key="comp1_elem1")
    with comp1_col3:
        comp1_elem2 = st.number_input("Mass of Element 2 (g):", value=16.0, step=0.1, key="comp1_elem2")
    
    st.markdown("**Compound 2**")
    comp2_col1, comp2_col2, comp2_col3 = st.columns(3)
    
    with comp2_col1:
        comp2_name = st.text_input("Name:", value="CO₂", key="comp2_name")
    with comp2_col2:
        comp2_elem1 = st.number_input("Mass of Element 1 (g):", value=12.0, step=0.1, key="comp2_elem1")
    with comp2_col3:
        comp2_elem2 = st.number_input("Mass of Element 2 (g):", value=32.0, step=0.1, key="comp2_elem2")
    
    st.markdown("---")
    
    if comp1_elem1 > 0 and comp2_elem1 > 0:
        ratio1 = comp1_elem2 / comp1_elem1
        ratio2 = comp2_elem2 / comp2_elem1
        
        ratio_of_ratios = ratio2 / ratio1 if ratio1 > 0 else 0
        
        def find_simple_ratio(decimal_ratio):
            """Convert decimal to simple whole number ratio"""
            for denom in range(1, 11):
                for numer in range(1, 11):
                    if abs((numer/denom) - decimal_ratio) < 0.1:
                        return numer, denom
            return None, None
        
        numer, denom = find_simple_ratio(ratio_of_ratios)
        
        result_col1, result_col2, result_col3 = st.columns(3)
        
        with result_col1:
            st.metric(label=f"{comp1_name} Ratio", value=f"{ratio1:.3f}")
        
        with result_col2:
            st.metric(label=f"{comp2_name} Ratio", value=f"{ratio2:.3f}")
        
        with result_col3:
            if numer and denom:
                st.success(f"**Simple Ratio**\n\n{numer}:{denom}")
            else:
                st.info(f"**Ratio**\n\n{ratio_of_ratios:.3f}:1")
        
        st.markdown("---")
        
        st.subheader("📊 Visual Comparison")
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            name='Element 1',
            x=[comp1_name, comp2_name],
            y=[comp1_elem1, comp2_elem1],
            marker_color='lightblue'
        ))
        
        fig.add_trace(go.Bar(
            name='Element 2',
            x=[comp1_name, comp2_name],
            y=[comp1_elem2, comp2_elem2],
            marker_color='lightcoral'
        ))
        
        fig.update_layout(
            title='Mass Comparison of Elements in Compounds',
            yaxis_title='Mass (g)',
            barmode='group',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        if numer and denom:
            st.success(f"✅ **Law of Multiple Proportions Verified!** The ratio of Element 2 masses for fixed Element 1 mass is {numer}:{denom}, a simple whole number ratio.")
        else:
            st.warning("⚠️ The ratio is not a simple whole number. Check your values or these may not follow the Law of Multiple Proportions.")

elif lesson_choice == "💨 Ideal Gas Law":
    st.title("💨 Ideal Gas Law")
    st.markdown("---")
    
    st.markdown("""
    ## The Law
    
    > **PV = nRT**
    
    Where:
    - **P** = Pressure (atm, Pa, mmHg)
    - **V** = Volume (L, m³)
    - **n** = Number of moles (mol)
    - **R** = Gas constant (0.08206 L·atm/(mol·K) or 8.314 J/(mol·K))
    - **T** = Temperature (K, always use Kelvin!)
    """)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📖 Explanation")
        st.markdown("""
        The Ideal Gas Law describes the behavior of ideal gases and relates four important properties: 
        pressure, volume, temperature, and amount of gas.
        
        ### Key Points:
        - ✅ Combines Boyle's, Charles's, and Avogadro's laws
        - ✅ Works well for most gases at moderate conditions
        - ✅ Temperature MUST be in Kelvin (K = °C + 273.15)
        - ✅ Choose R value based on pressure units
        
        ### When to Use:
        - Calculating any one variable when others are known
        - Predicting gas behavior
        - Stoichiometry problems involving gases
        - Real gases at low pressure and high temperature
        """)
    
    with col2:
        st.subheader("🎯 Example")
        st.markdown("""
        **Problem:**
        What is the pressure of 2.0 moles of gas in a 10.0 L container at 25°C?
        
        **Solution:**
        ```
        Given:
        n = 2.0 mol
        V = 10.0 L
        T = 25°C = 298.15 K
        R = 0.08206 L·atm/(mol·K)
        
        PV = nRT
        P = nRT/V
        P = (2.0)(0.08206)(298.15)/10.0
        P = 4.89 atm
        ```
        """)
    
    st.markdown("---")
    
    st.subheader("🧮 Interactive Ideal Gas Law Calculator")
    
    calc_mode = st.radio(
        "What do you want to calculate?",
        ["Pressure (P)", "Volume (V)", "Moles (n)", "Temperature (T)"],
        horizontal=True
    )
    
    st.markdown("---")
    
    input_col1, input_col2, input_col3, input_col4 = st.columns(4)
    
    with input_col1:
        if calc_mode != "Pressure (P)":
            pressure = st.number_input("Pressure (atm):", min_value=0.0, value=1.0, step=0.1)
        else:
            pressure = None
    
    with input_col2:
        if calc_mode != "Volume (V)":
            volume = st.number_input("Volume (L):", min_value=0.0, value=22.4, step=0.1)
        else:
            volume = None
    
    with input_col3:
        if calc_mode != "Moles (n)":
            moles = st.number_input("Moles (mol):", min_value=0.0, value=1.0, step=0.1)
        else:
            moles = None
    
    with input_col4:
        if calc_mode != "Temperature (T)":
            temp_c = st.number_input("Temperature (°C):", value=0.0, step=1.0)
            temperature = temp_c + 273.15
        else:
            temperature = None
    
    R = 0.08206  # L·atm/(mol·K)
    
    st.markdown("---")
    
    result_col1, result_col2 = st.columns([1, 2])
    
    with result_col1:
        if calc_mode == "Pressure (P)":
            if volume and moles and temperature and volume > 0:
                result = (moles * R * temperature) / volume
                st.success(f"### **P = {result:.4f} atm**")
                st.markdown(f"""
                **Calculation:**
                ```
                P = nRT/V
                P = ({moles} × {R} × {temperature:.2f}) / {volume}
                P = {result:.4f} atm
                ```
                """)
        
        elif calc_mode == "Volume (V)":
            if pressure and moles and temperature and pressure > 0:
                result = (moles * R * temperature) / pressure
                st.success(f"### **V = {result:.4f} L**")
                st.markdown(f"""
                **Calculation:**
                ```
                V = nRT/P
                V = ({moles} × {R} × {temperature:.2f}) / {pressure}
                V = {result:.4f} L
                ```
                """)
        
        elif calc_mode == "Moles (n)":
            if pressure and volume and temperature and temperature > 0 and R > 0:
                result = (pressure * volume) / (R * temperature)
                st.success(f"### **n = {result:.4f} mol**")
                st.markdown(f"""
                **Calculation:**
                ```
                n = PV/RT
                n = ({pressure} × {volume}) / ({R} × {temperature:.2f})
                n = {result:.4f} mol
                ```
                """)
        
        elif calc_mode == "Temperature (T)":
            if pressure and volume and moles and moles > 0 and R > 0:
                result = (pressure * volume) / (moles * R)
                result_c = result - 273.15
                st.success(f"### **T = {result:.2f} K**")
                st.success(f"### **T = {result_c:.2f} °C**")
                st.markdown(f"""
                **Calculation:**
                ```
                T = PV/nR
                T = ({pressure} × {volume}) / ({moles} × {R})
                T = {result:.2f} K
                T = {result_c:.2f} °C
                ```
                """)
    
    with result_col2:
        st.subheader("📊 Gas Behavior Visualization")
        
        if calc_mode == "Pressure (P)" and volume and moles and temperature:
            volumes = np.linspace(1, 50, 100)
            pressures = [(moles * R * temperature) / v for v in volumes]
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=volumes, y=pressures, mode='lines', name='P vs V'))
            fig.add_trace(go.Scatter(x=[volume], y=[result], mode='markers', 
                                    marker=dict(size=15, color='red'), name='Your Point'))
            fig.update_layout(title='Pressure vs Volume (Boyle\'s Law)',
                            xaxis_title='Volume (L)', yaxis_title='Pressure (atm)', height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        elif calc_mode == "Volume (V)" and pressure and moles and temperature:
            temps = np.linspace(200, 400, 100)
            volumes_calc = [(moles * R * t) / pressure for t in temps]
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=temps, y=volumes_calc, mode='lines', name='V vs T'))
            fig.add_trace(go.Scatter(x=[temperature], y=[result], mode='markers',
                                    marker=dict(size=15, color='red'), name='Your Point'))
            fig.update_layout(title='Volume vs Temperature (Charles\'s Law)',
                            xaxis_title='Temperature (K)', yaxis_title='Volume (L)', height=400)
            st.plotly_chart(fig, use_container_width=True)

elif lesson_choice == "🌡️ Combined Gas Law":
    st.title("🌡️ Combined Gas Law")
    st.markdown("---")
    
    st.markdown("""
    ## The Law
    
    > **(P₁V₁)/T₁ = (P₂V₂)/T₂**
    
    Where:
    - **P₁, P₂** = Initial and final pressure
    - **V₁, V₂** = Initial and final volume
    - **T₁, T₂** = Initial and final temperature (in Kelvin!)
    - **n** = constant (amount of gas doesn't change)
    """)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📖 Explanation")
        st.markdown("""
        The Combined Gas Law relates pressure, volume, and temperature for a fixed amount of gas. 
        It combines Boyle's Law, Charles's Law, and Gay-Lussac's Law into one equation.
        
        ### Key Points:
        - ✅ Used when amount of gas (n) is constant
        - ✅ Relates initial and final states
        - ✅ Temperature MUST be in Kelvin
        - ✅ Pressure and volume units must be consistent
        
        ### Special Cases:
        - **Boyle's Law** (T constant): P₁V₁ = P₂V₂
        - **Charles's Law** (P constant): V₁/T₁ = V₂/T₂
        - **Gay-Lussac's Law** (V constant): P₁/T₁ = P₂/T₂
        """)
    
    with col2:
        st.subheader("🎯 Example")
        st.markdown("""
        **Problem:**
        A gas at 1.0 atm, 2.0 L, and 300 K is heated to 400 K and compressed to 1.5 L. What's the new pressure?
        
        **Solution:**
        ```
        (P₁V₁)/T₁ = (P₂V₂)/T₂
        
        P₂ = (P₁V₁T₂)/(T₁V₂)
        
        P₂ = (1.0 × 2.0 × 400)/(300 × 1.5)
        
        P₂ = 1.78 atm
        ```
        """)
    
    st.markdown("---")
    
    st.subheader("🧮 Interactive Combined Gas Law Calculator")
    
    st.markdown("**Initial State**")
    init_col1, init_col2, init_col3 = st.columns(3)
    
    with init_col1:
        P1 = st.number_input("P₁ (atm):", min_value=0.0, value=1.0, step=0.1, key="P1")
    with init_col2:
        V1 = st.number_input("V₁ (L):", min_value=0.0, value=2.0, step=0.1, key="V1")
    with init_col3:
        T1_c = st.number_input("T₁ (°C):", value=25.0, step=1.0, key="T1")
        T1 = T1_c + 273.15
    
    st.markdown("**Final State** (leave one field to calculate)")
    
    calc_what = st.radio(
        "What do you want to calculate?",
        ["P₂ (Pressure)", "V₂ (Volume)", "T₂ (Temperature)"],
        horizontal=True
    )
    
    final_col1, final_col2, final_col3 = st.columns(3)
    
    with final_col1:
        if calc_what != "P₂ (Pressure)":
            P2 = st.number_input("P₂ (atm):", min_value=0.0, value=2.0, step=0.1, key="P2")
        else:
            P2 = None
    
    with final_col2:
        if calc_what != "V₂ (Volume)":
            V2 = st.number_input("V₂ (L):", min_value=0.0, value=1.5, step=0.1, key="V2")
        else:
            V2 = None
    
    with final_col3:
        if calc_what != "T₂ (Temperature)":
            T2_c = st.number_input("T₂ (°C):", value=100.0, step=1.0, key="T2")
            T2 = T2_c + 273.15
        else:
            T2 = None
    
    st.markdown("---")
    
    if P1 > 0 and V1 > 0 and T1 > 0:
        if calc_what == "P₂ (Pressure)" and V2 and T2 and V2 > 0 and T2 > 0:
            result = (P1 * V1 * T2) / (T1 * V2)
            
            col_a, col_b = st.columns([1, 2])
            with col_a:
                st.success(f"### **P₂ = {result:.4f} atm**")
                st.markdown(f"""
                **Calculation:**
                ```
                P₂ = (P₁V₁T₂)/(T₁V₂)
                P₂ = ({P1} × {V1} × {T2:.2f}) / ({T1:.2f} × {V2})
                P₂ = {result:.4f} atm
                ```
                """)
            
            with col_b:
                st.subheader("📊 State Comparison")
                fig = go.Figure()
                fig.add_trace(go.Bar(
                    x=['Initial State', 'Final State'],
                    y=[P1, result],
                    name='Pressure (atm)',
                    marker_color='lightblue'
                ))
                fig.update_layout(title='Pressure Change', yaxis_title='Pressure (atm)', height=300)
                st.plotly_chart(fig, use_container_width=True)
        
        elif calc_what == "V₂ (Volume)" and P2 and T2 and P2 > 0 and T2 > 0:
            result = (P1 * V1 * T2) / (T1 * P2)
            
            col_a, col_b = st.columns([1, 2])
            with col_a:
                st.success(f"### **V₂ = {result:.4f} L**")
                st.markdown(f"""
                **Calculation:**
                ```
                V₂ = (P₁V₁T₂)/(T₁P₂)
                V₂ = ({P1} × {V1} × {T2:.2f}) / ({T1:.2f} × {P2})
                V₂ = {result:.4f} L
                ```
                """)
            
            with col_b:
                st.subheader("📊 State Comparison")
                fig = go.Figure()
                fig.add_trace(go.Bar(
                    x=['Initial State', 'Final State'],
                    y=[V1, result],
                    name='Volume (L)',
                    marker_color='lightcoral'
                ))
                fig.update_layout(title='Volume Change', yaxis_title='Volume (L)', height=300)
                st.plotly_chart(fig, use_container_width=True)
        
        elif calc_what == "T₂ (Temperature)" and P2 and V2 and P2 > 0 and V2 > 0:
            result = (P2 * V2 * T1) / (P1 * V1)
            result_c = result - 273.15
            
            col_a, col_b = st.columns([1, 2])
            with col_a:
                st.success(f"### **T₂ = {result:.2f} K**")
                st.success(f"### **T₂ = {result_c:.2f} °C**")
                st.markdown(f"""
                **Calculation:**
                ```
                T₂ = (P₂V₂T₁)/(P₁V₁)
                T₂ = ({P2} × {V2} × {T1:.2f}) / ({P1} × {V1})
                T₂ = {result:.2f} K
                T₂ = {result_c:.2f} °C
                ```
                """)
            
            with col_b:
                st.subheader("📊 State Comparison")
                fig = go.Figure()
                fig.add_trace(go.Bar(
                    x=['Initial State', 'Final State'],
                    y=[T1, result],
                    name='Temperature (K)',
                    marker_color='lightgreen'
                ))
                fig.update_layout(title='Temperature Change', yaxis_title='Temperature (K)', height=300)
                st.plotly_chart(fig, use_container_width=True)

elif lesson_choice == "🧪 Stoichiometry":
    st.title("🧪 Stoichiometry")
    st.markdown("---")
    
    st.markdown("""
    ## What is Stoichiometry?
    
    > **Stoichiometry** is the calculation of quantities in chemical reactions based on balanced equations.
    
    It allows us to predict:
    - How much product will form
    - How much reactant is needed
    - Which reactant is limiting
    - Percent yield of reactions
    """)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📖 Key Concepts")
        st.markdown("""
        ### Mole Ratios
        From balanced equations, we get mole ratios between substances.
        
        **Example:** 2H₂ + O₂ → 2H₂O
        - 2 moles H₂ : 1 mole O₂ : 2 moles H₂O
        
        ### Stoichiometric Calculations
        1. **Balance the equation**
        2. **Convert given quantity to moles**
        3. **Use mole ratio** from equation
        4. **Convert to desired units**
        
        ### Limiting Reactant
        The reactant that runs out first, limiting product formation.
        
        ### Percent Yield
        ```
        % Yield = (Actual Yield / Theoretical Yield) × 100%
        ```
        """)
    
    with col2:
        st.subheader("🎯 Example")
        st.markdown("""
        **Problem:**
        How many grams of H₂O form from 4.0 g H₂?
        
        **Equation:**
        ```
        2H₂ + O₂ → 2H₂O
        ```
        
        **Solution:**
        ```
        1. Moles H₂:
           4.0 g ÷ 2.0 g/mol = 2.0 mol
        
        2. Mole ratio:
           2 mol H₂ : 2 mol H₂O
           So 2.0 mol H₂ → 2.0 mol H₂O
        
        3. Mass H₂O:
           2.0 mol × 18.0 g/mol = 36.0 g
        ```
        """)
    
    st.markdown("---")
    
    st.subheader("🧮 Interactive Stoichiometry Calculator")
    
    st.markdown("**Enter a balanced chemical equation:**")
    st.info("💡 Example format: 2H2 + O2 → 2H2O")
    
    equation = st.text_input("Balanced equation:", value="2H2 + O2 → 2H2O")
    
    st.markdown("---")
    
    calc_type = st.radio(
        "Type of calculation:",
        ["Mass to Mass", "Moles to Moles", "Limiting Reactant", "Percent Yield"],
        horizontal=True
    )
    
    if calc_type == "Mass to Mass":
        st.markdown("**Mass to Mass Conversion**")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            given_substance = st.text_input("Given substance:", value="H2")
            given_mass = st.number_input("Mass (g):", min_value=0.0, value=4.0, step=0.1)
            given_molar_mass = st.number_input("Molar mass (g/mol):", min_value=0.0, value=2.0, step=0.1)
        
        with col2:
            st.markdown("**Mole Ratio**")
            coeff_given = st.number_input("Coefficient of given:", min_value=1, value=2, step=1)
            coeff_wanted = st.number_input("Coefficient of wanted:", min_value=1, value=2, step=1)
        
        with col3:
            wanted_substance = st.text_input("Wanted substance:", value="H2O")
            wanted_molar_mass = st.number_input("Molar mass (g/mol):", min_value=0.0, value=18.0, step=0.1)
        
        if given_molar_mass > 0 and wanted_molar_mass > 0 and coeff_given > 0:
            moles_given = given_mass / given_molar_mass
            moles_wanted = moles_given * (coeff_wanted / coeff_given)
            mass_wanted = moles_wanted * wanted_molar_mass
            
            st.markdown("---")
            
            st.success(f"""
            ### **Result: {mass_wanted:.4f} g of {wanted_substance}**
            
            **Step-by-step:**
            1. Moles of {given_substance}: {given_mass} g ÷ {given_molar_mass} g/mol = {moles_given:.4f} mol
            2. Mole ratio: {coeff_given} {given_substance} : {coeff_wanted} {wanted_substance}
            3. Moles of {wanted_substance}: {moles_given:.4f} mol × ({coeff_wanted}/{coeff_given}) = {moles_wanted:.4f} mol
            4. Mass of {wanted_substance}: {moles_wanted:.4f} mol × {wanted_molar_mass} g/mol = {mass_wanted:.4f} g
            """)
            
            st.subheader("📊 Conversion Flow")
            fig = go.Figure()
            
            steps = ['Given Mass', 'Moles Given', 'Moles Wanted', 'Wanted Mass']
            values = [given_mass, moles_given, moles_wanted, mass_wanted]
            
            fig.add_trace(go.Scatter(
                x=steps,
                y=values,
                mode='lines+markers',
                marker=dict(size=15, color='lightblue'),
                line=dict(width=3)
            ))
            
            fig.update_layout(
                title='Stoichiometric Conversion Path',
                yaxis_title='Value',
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
    
    elif calc_type == "Moles to Moles":
        st.markdown("**Moles to Moles Conversion**")
        
        col1, col2 = st.columns(2)
        
        with col1:
            given_substance = st.text_input("Given substance:", value="H2")
            given_moles = st.number_input("Moles:", min_value=0.0, value=2.0, step=0.1)
            coeff_given = st.number_input("Coefficient:", min_value=1, value=2, step=1)
        
        with col2:
            wanted_substance = st.text_input("Wanted substance:", value="H2O")
            coeff_wanted = st.number_input("Coefficient:", min_value=1, value=2, step=1)
        
        if coeff_given > 0:
            moles_wanted = given_moles * (coeff_wanted / coeff_given)
            
            st.markdown("---")
            
            st.success(f"""
            ### **Result: {moles_wanted:.4f} mol of {wanted_substance}**
            
            **Calculation:**
            ```
            Mole ratio: {coeff_given} {given_substance} : {coeff_wanted} {wanted_substance}
            Moles of {wanted_substance} = {given_moles} mol × ({coeff_wanted}/{coeff_given})
            Moles of {wanted_substance} = {moles_wanted:.4f} mol
            ```
            """)
    
    elif calc_type == "Limiting Reactant":
        st.markdown("**Limiting Reactant Determination**")
        
        st.markdown("**Reactant 1**")
        col1a, col1b, col1c = st.columns(3)
        with col1a:
            react1_name = st.text_input("Name:", value="H2", key="r1name")
        with col1b:
            react1_mass = st.number_input("Mass (g):", value=4.0, step=0.1, key="r1mass")
        with col1c:
            react1_mm = st.number_input("Molar mass (g/mol):", value=2.0, step=0.1, key="r1mm")
        
        react1_coeff = st.number_input("Coefficient in equation:", value=2, step=1, key="r1coeff")
        
        st.markdown("**Reactant 2**")
        col2a, col2b, col2c = st.columns(3)
        with col2a:
            react2_name = st.text_input("Name:", value="O2", key="r2name")
        with col2b:
            react2_mass = st.number_input("Mass (g):", value=32.0, step=0.1, key="r2mass")
        with col2c:
            react2_mm = st.number_input("Molar mass (g/mol):", value=32.0, step=0.1, key="r2mm")
        
        react2_coeff = st.number_input("Coefficient in equation:", value=1, step=1, key="r2coeff")
        
        if react1_mm > 0 and react2_mm > 0 and react1_coeff > 0 and react2_coeff > 0:
            moles1 = react1_mass / react1_mm
            moles2 = react2_mass / react2_mm
            
            ratio1 = moles1 / react1_coeff
            ratio2 = moles2 / react2_coeff
            
            st.markdown("---")
            
            if ratio1 < ratio2:
                limiting = react1_name
                excess = react2_name
                limiting_moles = moles1
            else:
                limiting = react2_name
                excess = react1_name
                limiting_moles = moles2
            
            st.error(f"### **Limiting Reactant: {limiting}**")
            st.info(f"**Excess Reactant: {excess}**")
            
            st.markdown(f"""
            **Analysis:**
            - {react1_name}: {react1_mass} g ÷ {react1_mm} g/mol = {moles1:.4f} mol
              - Mole ratio: {moles1:.4f} / {react1_coeff} = {ratio1:.4f}
            
            - {react2_name}: {react2_mass} g ÷ {react2_mm} g/mol = {moles2:.4f} mol
              - Mole ratio: {moles2:.4f} / {react2_coeff} = {ratio2:.4f}
            
            The reactant with the **smaller ratio** is limiting!
            """)
            
            fig = go.Figure()
            fig.add_trace(go.Bar(
                x=[react1_name, react2_name],
                y=[ratio1, ratio2],
                marker_color=['red' if ratio1 < ratio2 else 'green',
                             'red' if ratio2 < ratio1 else 'green']
            ))
            fig.update_layout(title='Mole Ratio Comparison (Lower = Limiting)',
                            yaxis_title='Mole Ratio', height=400)
            st.plotly_chart(fig, use_container_width=True)
    
    elif calc_type == "Percent Yield":
        st.markdown("**Percent Yield Calculation**")
        
        col1, col2 = st.columns(2)
        
        with col1:
            theoretical = st.number_input("Theoretical yield (g):", min_value=0.0, value=10.0, step=0.1)
        
        with col2:
            actual = st.number_input("Actual yield (g):", min_value=0.0, value=8.5, step=0.1)
        
        if theoretical > 0:
            percent_yield = (actual / theoretical) * 100
            
            st.markdown("---")
            
            if percent_yield > 100:
                st.warning(f"### **Percent Yield: {percent_yield:.2f}%**")
                st.warning("⚠️ Percent yield > 100% suggests experimental error or impure product!")
            elif percent_yield >= 80:
                st.success(f"### **Percent Yield: {percent_yield:.2f}%**")
                st.success("✅ Excellent yield!")
            elif percent_yield >= 60:
                st.info(f"### **Percent Yield: {percent_yield:.2f}%**")
                st.info("👍 Good yield!")
            else:
                st.warning(f"### **Percent Yield: {percent_yield:.2f}%**")
                st.warning("⚠️ Low yield - consider optimizing reaction conditions.")
            
            st.markdown(f"""
            **Calculation:**
            ```
            % Yield = (Actual / Theoretical) × 100%
            % Yield = ({actual} g / {theoretical} g) × 100%
            % Yield = {percent_yield:.2f}%
            ```
            """)
            
            fig = go.Figure()
            fig.add_trace(go.Bar(
                x=['Theoretical', 'Actual'],
                y=[theoretical, actual],
                marker_color=['lightblue', 'lightcoral']
            ))
            fig.update_layout(title='Yield Comparison', yaxis_title='Mass (g)', height=400)
            st.plotly_chart(fig, use_container_width=True)

elif lesson_choice == "🎯 Practice Problems":
    st.title("🎯 Practice Problems")
    st.markdown("---")
    
    st.markdown("""
    ## Test Your Understanding!
    
    Try these practice problems to reinforce your knowledge of fundamental chemistry laws and constants.
    """)
    
    problem_set = st.selectbox(
        "Choose a problem set:",
        [
            "Fundamental Constants",
            "Conservation of Mass",
            "Definite Proportions",
            "Ideal Gas Law",
            "Combined Gas Law",
            "Stoichiometry"
        ]
    )
    
    st.markdown("---")
    
    if problem_set == "Fundamental Constants":
        st.subheader("Problem 1: Avogadro's Number")
        st.markdown("""
        **Question:** How many atoms are in 3.5 moles of carbon?
        
        **Given:**
        - n = 3.5 mol
        - Nₐ = 6.022 × 10²³ mol⁻¹
        """)
        
        with st.expander("Show Solution"):
            st.markdown("""
            **Solution:**
            ```
            Number of atoms = n × Nₐ
            Number of atoms = 3.5 mol × 6.022 × 10²³ mol⁻¹
            Number of atoms = 2.11 × 10²⁴ atoms
            ```
            
            **Answer: 2.11 × 10²⁴ atoms**
            """)
        
        st.markdown("---")
        
        st.subheader("Problem 2: Molar Mass")
        st.markdown("""
        **Question:** If 2.5 × 10²⁴ molecules of a substance have a mass of 100 g, what is the molar mass?
        
        **Given:**
        - Number of molecules = 2.5 × 10²⁴
        - Mass = 100 g
        """)
        
        with st.expander("Show Solution"):
            st.markdown("""
            **Solution:**
            ```
            Step 1: Find moles
            n = Number / Nₐ
            n = 2.5 × 10²⁴ / 6.022 × 10²³
            n = 4.15 mol
            
            Step 2: Find molar mass
            Molar mass = mass / moles
            Molar mass = 100 g / 4.15 mol
            Molar mass = 24.1 g/mol
            ```
            
            **Answer: 24.1 g/mol (approximately magnesium)**
            """)
    
    elif problem_set == "Conservation of Mass":
        st.subheader("Problem 1: Combustion Reaction")
        st.markdown("""
        **Question:** When 12 g of carbon burns completely in oxygen, 44 g of CO₂ is formed. 
        How much oxygen was consumed?
        
        **Reaction:** C + O₂ → CO₂
        """)
        
        with st.expander("Show Solution"):
            st.markdown("""
            **Solution:**
            ```
            Mass of reactants = Mass of products
            Mass C + Mass O₂ = Mass CO₂
            12 g + Mass O₂ = 44 g
            Mass O₂ = 44 g - 12 g
            Mass O₂ = 32 g
            ```
            
            **Answer: 32 g of O₂**
            """)
        
        st.markdown("---")
        
        st.subheader("Problem 2: Decomposition")
        st.markdown("""
        **Question:** 100 g of calcium carbonate (CaCO₃) decomposes to form 56 g of calcium oxide (CaO) 
        and carbon dioxide (CO₂). What mass of CO₂ is produced?
        
        **Reaction:** CaCO₃ → CaO + CO₂
        """)
        
        with st.expander("Show Solution"):
            st.markdown("""
            **Solution:**
            ```
            Mass of reactants = Mass of products
            Mass CaCO₃ = Mass CaO + Mass CO₂
            100 g = 56 g + Mass CO₂
            Mass CO₂ = 100 g - 56 g
            Mass CO₂ = 44 g
            ```
            
            **Answer: 44 g of CO₂**
            """)
    
    elif problem_set == "Definite Proportions":
        st.subheader("Problem 1: Water Composition")
        st.markdown("""
        **Question:** A sample of water contains 8.0 g of oxygen. How much hydrogen does it contain?
        
        **Given:** Water is 88.81% oxygen and 11.19% hydrogen by mass.
        """)
        
        with st.expander("Show Solution"):
            st.markdown("""
            **Solution:**
            ```
            If 88.81% is oxygen (8.0 g), then total mass is:
            Total mass = 8.0 g / 0.8881 = 9.01 g
            
            Mass of hydrogen = 9.01 g - 8.0 g = 1.01 g
            
            Or using ratio:
            H/O = 11.19/88.81
            Mass H = 8.0 g × (11.19/88.81)
            Mass H = 1.01 g
            ```
            
            **Answer: 1.01 g of hydrogen**
            """)
        
        st.markdown("---")
        
        st.subheader("Problem 2: Compound Purity")
        st.markdown("""
        **Question:** A 50 g sample claimed to be pure NaCl contains 19 g of sodium. 
        Is it pure? (NaCl is 39.34% Na by mass)
        """)
        
        with st.expander("Show Solution"):
            st.markdown("""
            **Solution:**
            ```
            Expected mass of Na in pure NaCl:
            Mass Na = 50 g × 0.3934 = 19.67 g
            
            Actual mass of Na = 19 g
            
            Percent purity = (19 / 19.67) × 100% = 96.6%
            ```
            
            **Answer: Not pure - only 96.6% pure NaCl**
            """)
    
    elif problem_set == "Ideal Gas Law":
        st.subheader("Problem 1: Finding Moles")
        st.markdown("""
        **Question:** A gas occupies 5.0 L at 2.0 atm and 300 K. How many moles of gas are present?
        
        **Given:** R = 0.08206 L·atm/(mol·K)
        """)
        
        with st.expander("Show Solution"):
            st.markdown("""
            **Solution:**
            ```
            PV = nRT
            n = PV / RT
            n = (2.0 atm × 5.0 L) / (0.08206 L·atm/(mol·K) × 300 K)
            n = 10.0 / 24.618
            n = 0.406 mol
            ```
            
            **Answer: 0.406 mol**
            """)
        
        st.markdown("---")
        
        st.subheader("Problem 2: STP Conditions")
        st.markdown("""
        **Question:** What volume does 2.0 moles of an ideal gas occupy at STP?
        
        **Given:** STP = 273.15 K and 1.0 atm
        """)
        
        with st.expander("Show Solution"):
            st.markdown("""
            **Solution:**
            ```
            PV = nRT
            V = nRT / P
            V = (2.0 mol × 0.08206 L·atm/(mol·K) × 273.15 K) / 1.0 atm
            V = 44.8 L
            
            Or use molar volume at STP:
            V = n × 22.4 L/mol = 2.0 × 22.4 = 44.8 L
            ```
            
            **Answer: 44.8 L**
            """)
    
    elif problem_set == "Combined Gas Law":
        st.subheader("Problem 1: Temperature Change")
        st.markdown("""
        **Question:** A gas at 1.0 atm and 300 K occupies 10.0 L. If heated to 400 K at constant pressure, 
        what is the new volume?
        """)
        
        with st.expander("Show Solution"):
            st.markdown("""
            **Solution:**
            ```
            At constant pressure, use Charles's Law:
            V₁/T₁ = V₂/T₂
            
            V₂ = V₁ × T₂ / T₁
            V₂ = 10.0 L × 400 K / 300 K
            V₂ = 13.3 L
            ```
            
            **Answer: 13.3 L**
            """)
        
        st.markdown("---")
        
        st.subheader("Problem 2: All Variables Change")
        st.markdown("""
        **Question:** A gas at 2.0 atm, 5.0 L, and 300 K is changed to 1.0 atm and 400 K. 
        What is the new volume?
        """)
        
        with st.expander("Show Solution"):
            st.markdown("""
            **Solution:**
            ```
            (P₁V₁)/T₁ = (P₂V₂)/T₂
            
            V₂ = (P₁V₁T₂) / (P₂T₁)
            V₂ = (2.0 atm × 5.0 L × 400 K) / (1.0 atm × 300 K)
            V₂ = 4000 / 300
            V₂ = 13.3 L
            ```
            
            **Answer: 13.3 L**
            """)
    
    elif problem_set == "Stoichiometry":
        st.subheader("Problem 1: Mass to Mass")
        st.markdown("""
        **Question:** How many grams of water are produced when 4.0 g of hydrogen reacts with excess oxygen?
        
        **Reaction:** 2H₂ + O₂ → 2H₂O
        
        **Molar masses:** H₂ = 2.0 g/mol, H₂O = 18.0 g/mol
        """)
        
        with st.expander("Show Solution"):
            st.markdown("""
            **Solution:**
            ```
            Step 1: Moles of H₂
            n(H₂) = 4.0 g / 2.0 g/mol = 2.0 mol
            
            Step 2: Mole ratio (2:2 = 1:1)
            n(H₂O) = 2.0 mol
            
            Step 3: Mass of H₂O
            mass = 2.0 mol × 18.0 g/mol = 36.0 g
            ```
            
            **Answer: 36.0 g of H₂O**
            """)
        
        st.markdown("---")
        
        st.subheader("Problem 2: Limiting Reactant")
        st.markdown("""
        **Question:** 10.0 g of aluminum reacts with 10.0 g of oxygen. Which is the limiting reactant?
        
        **Reaction:** 4Al + 3O₂ → 2Al₂O₃
        
        **Molar masses:** Al = 27.0 g/mol, O₂ = 32.0 g/mol
        """)
        
        with st.expander("Show Solution"):
            st.markdown("""
            **Solution:**
            ```
            Moles of Al = 10.0 g / 27.0 g/mol = 0.370 mol
            Moles of O₂ = 10.0 g / 32.0 g/mol = 0.313 mol
            
            Mole ratios from equation:
            Al: 0.370 / 4 = 0.0925
            O₂: 0.313 / 3 = 0.104
            
            Aluminum has the smaller ratio!
            ```
            
            **Answer: Aluminum is the limiting reactant**
            """)
    
    st.markdown("---")
    st.success("🎉 **Great job practicing!** Keep working through problems to master these concepts.")

st.sidebar.markdown("---")
st.sidebar.info("""
**💡 Tips for Success:**
- Always convert temperature to Kelvin
- Balance equations first
- Keep track of units
- Show your work step-by-step
- Practice regularly!
""")

st.sidebar.markdown("---")
st.sidebar.markdown("**⚗️ Chemistry Fundamentals** | Interactive Learning Tool")
