import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Consoleflare Analytics Portal", page_icon="♾️")

st.title(":red[Data]  :blue[Analytics] Portal")
st.subheader(":gray[Analyse your Consoleflare data with ease!]", divider="rainbow")

file = st.file_uploader("Upload your CSV or Excel file", type=["csv", "xlsx"])

data = None
result = None   

# LOAD DATA 
if file is not None:
    if file.name.endswith(".csv"):
        data = pd.read_csv(file)
    else:
        data = pd.read_excel(file)

    st.success("Dataframe Loaded Successfully!")
    st.dataframe(data)

    #  VALUE COUNT 
    st.subheader(":blue[Column Values To Count]", divider="orange")

    with st.expander("Value Count"):
        col1, col2 = st.columns(2)

        with col1:
            column = st.selectbox("Choose Column Name", options=data.columns)

        with col2:
            toprows = st.number_input("Top Rows", min_value=1, step=1, value=5)

        if st.button("Count Values"):
            result = data[column].value_counts().reset_index().head(toprows)
            result.columns = [column, "Count"]
            st.dataframe(result)

            fig_bar = px.bar(result, x=column, y="Count")
            st.plotly_chart(fig_bar, use_container_width=True)

            fig_pie = px.pie(result, names=column, values="Count")
            st.plotly_chart(fig_pie, use_container_width=True)

            fig_line = px.line(result, x=column, y="Count", text="Count")
            st.plotly_chart(fig_line, use_container_width=True)

    #  GROUP BY 
    st.subheader(':blue[Groupby : Simplify your data analysis]', divider="green")

    with st.expander('Group By your Columns'):
        col1, col2, col3 = st.columns(3)

        with col1:
            groupby_col = st.multiselect('Choose Column(s) to Group By',options=list(data.columns))

        with col2:
            agg_col = st.selectbox('Select Column for Operation',options=list(data.columns))

        with col3:
            operation = st.selectbox('Choose Operation',options=['Sum', 'Mean', 'Count', 'Max', 'Min'])

        if groupby_col:
            result = data.groupby(groupby_col).agg({agg_col: operation.lower()} ).reset_index()

            st.dataframe(result)

            #  VISUALIZATION 
            st.subheader(':blue[Data Visualization]', divider="green")

            graphs = st.selectbox('Choose your graph',options=['line', 'bar', 'scatter', 'pie', 'sunburst'])

            if graphs == 'line':
                x_axis = st.selectbox('X axis', result.columns)
                y_axis = st.selectbox('Y axis', result.columns)
                color = st.selectbox('Color', [None] + list(result.columns))
                fig = px.line(result, x=x_axis, y=y_axis, color=color, markers=True)
                st.plotly_chart(fig, use_container_width=True)

            elif graphs == 'bar':
                x_axis = st.selectbox('X axis', result.columns)
                y_axis = st.selectbox('Y axis', result.columns)
                color = st.selectbox('Color', [None] + list(result.columns))
                fig = px.bar(result, x=x_axis, y=y_axis, color=color)
                st.plotly_chart(fig, use_container_width=True)

            elif graphs == 'scatter':
                x_axis = st.selectbox('X axis', result.columns)
                y_axis = st.selectbox('Y axis', result.columns)
                color = st.selectbox('Color', [None] + list(result.columns))
                size = st.selectbox('Size', [None] + list(result.columns))
                fig = px.scatter(result, x=x_axis, y=y_axis, color=color, size=size)
                st.plotly_chart(fig, use_container_width=True)

            elif graphs == 'pie':
                names = st.selectbox('Names', result.columns)
                values = st.selectbox('Values', result.columns)
                fig = px.pie(result, names=names, values=values)
                st.plotly_chart(fig, use_container_width=True)

            elif graphs == 'sunburst':
                path = st.multiselect('Path', result.columns)
                values = st.selectbox('Values', result.columns)
                fig = px.sunburst(result, path=path, values=values)
                st.plotly_chart(fig, use_container_width=True)
