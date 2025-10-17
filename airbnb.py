import pandas as pd
import streamlit as st
from streamlit_option_menu import option_menu
from PIL import Image
import plotly.express as px
import numpy as np

st.set_page_config(page_title="World Map", layout="wide")
#st.set_page_config(layout="wide")
st.title("Airbnb Data Analysis")
st.write("")

df =pd.read_csv(r"C:\Users\salom\OneDrive\Desktop\Alfred\airbnb\Airbnb.csv") 

with st.sidebar:
    select = option_menu("Main menu", ["Home", "Data Exploration", "About"])

if select == "Home":
    image1= Image.open(r"C:\Users\salom\OneDrive\Desktop\Alfred\airbnb\image.jpg")
    st.image(image1)

    st.header("About Airbnb")
    st.write("")
    st.write('''***Airbnb is an online marketplace that connects people who want to rent out
              their property with people who are looking for accommodations,
              typically for short stays. Airbnb offers hosts a relatively easy way to
              earn some income from their property.Guests often find that Airbnb rentals
              are cheaper and homier than hotels.***''')
    st.write("")
    st.write('''***Airbnb Inc (Airbnb) operates an online platform for hospitality services.
                  The company provides a mobile application (app) that enables users to list,
                  discover, and book unique accommodations across the world.
                  The app allows hosts to list their properties for lease,
                  and enables guests to rent or lease on a short-term basis,
                  which includes vacation rentals, apartment rentals, homestays, castles,
                  tree houses and hotel rooms. The company has presence in China, India, Japan,
                  Australia, Canada, Austria, Germany, Switzerland, Belgium, Denmark, France, Italy,
                  Norway, Portugal, Russia, Spain, Sweden, the UK, and others.
                  Airbnb is headquartered in San Francisco, California, the US.***''')
    
    st.header("Background of Airbnb")
    st.write("")
    st.write('''***Airbnb was born in 2007 when two Hosts welcomed three guests to their
              San Francisco home, and has since grown to over 4 million Hosts who have
                welcomed over 1.5 billion guest arrivals in almost every country across the globe.***''')

if select == "Data Exploration":
    tab1, tab2, tab3, tab4, tab5 =st.tabs(["Price Analysis", "Availability Analysis", 
                                    "Location Based", "Geospatial Visualization",
                                    "Top Charts"])
    
    with tab1:
        st.title("PRICE DIFFERENCE")
        col1, col2 = st.columns(2)


        with col1:
            country = st.selectbox("Select the country",df["country"].unique())

            df1=df[df["country"] == country]

            df1.reset_index(drop=True, inplace=True)

            room_type = st.selectbox("Select the room type",df["room_type"].unique())


            df2=df1[df1["room_type"]== room_type]

            df_bar=df2.groupby("property_type").agg({"price":"sum",
                                          "review_scores":"mean",
                                            "number_of_reviews":"sum"})
            df_bar.reset_index(inplace=True)

            fig_bar = px.bar(df_bar, x="property_type", y="price", title="Price for Property_type",
                 hover_data=["number_of_reviews","review_scores"], width=700, height=500,
                 color_discrete_sequence=px.colors.sequential.Rainbow)
            
            st.plotly_chart(fig_bar)


        with col2:
            property_type = st.selectbox("Select the room type",df["property_type"].unique())
            df3 =df2[df2["property_type"] == property_type]


            df_pie=df3.groupby("host_response_time")[["price","bedrooms"]].sum()
            df_pie.reset_index(inplace=True)


            fig_pie= px.pie(df_pie, title="Price Diffrence Based On Host Response Time", names="host_response_time", values="price",
                            hover_data=["bedrooms"],color_discrete_sequence=px.colors.sequential.Rainbow,
                            height=500, width=300)
            
            st.plotly_chart(fig_pie)



    with tab2:
        st.title("Availability Analysis")
        col1, col2 = st.columns(2)


        with col1:
            country = st.selectbox("Select the countrys",df["country"].unique())

            df1=df[df["country"] == country]

            df1.reset_index(drop=True, inplace=True)

            room_type = st.selectbox("Select the property_type",df["property_type"].unique())
            df2=df1[df1["property_type"]== room_type]

            df_sun_a30=px.sunburst(df2, path=["bed_type","room_type","is_location_exact"],
                                    values="availability_30", title="Availability_30",
                                    color_discrete_sequence=px.colors.sequential.Rainbow)
            
            st.plotly_chart(df_sun_a30, use_container_width=True)



        with col2:
            st.write("")
            st.write("")
            st.write("")
            st.write("")
            st.write("")
            st.write("")
            st.write("")
            st.write("")
            st.write("")
            st.write("")
            st.write("")


            df_sun_a60=px.sunburst(df2, path=["bed_type","room_type","is_location_exact"], 
                                   values="availability_60", title="Availability_60",
                                    color_discrete_sequence=px.colors.sequential.Pinkyl_r)

            
            st.plotly_chart(df_sun_a60, use_container_width=True)

        col3, col4 =st.columns(2)

        with col3:
            df_sun_a90=px.sunburst(df2, path=["bed_type","room_type","is_location_exact"],
                                    values="availability_90", title="Availability_90",
                                    color_discrete_sequence=px.colors.sequential.Bluered)


            st.plotly_chart(df_sun_a90, use_container_width=True)

        with col4:
            df_sun_a365=px.sunburst(df2, path=["bed_type","room_type","is_location_exact"],
                                     values="availability_365", title="Availability_365",
                                    color_discrete_sequence=px.colors.sequential.Greens_r)

            
            st.plotly_chart(df_sun_a365, use_container_width=True)

        roomtype=st.selectbox("Select the roomtype", df2["room_type"].unique())
        df3=df2[df2["room_type"]== roomtype]
        df3.reset_index(drop=True, inplace=True)

        df3.groupby("host_response_time")[["availability_30", "availability_60", 
                                           "availability_90", "availability_365"]].sum()
        
        
        fig_bar=px.bar(df3, x="host_response_time", y=["availability_30", "availability_60",
                       "availability_90", "availability_365"], barmode="group", title="AVAILABILITY BASED ON HOST RESPONSE TIME")

        st.plotly_chart(fig_bar)


    with tab3:

        st.title("LOCATION ANALYSIS")
        st.write("")

        def datafr():
            df= pd.read_csv("C:/Users/salom/OneDrive/Desktop/Alfred/airbnb/Airbnb.csv")
            return df

        df_l= datafr()

        country_l= st.selectbox("Select the Country_l",df_l["country"].unique())

        df1_l= df_l[df_l["country"] == country_l]
        df1_l.reset_index(drop= True, inplace= True)

        proper_ty_l= st.selectbox("Select the Property_type_l",df1_l["property_type"].unique())

        df2_l= df1_l[df1_l["property_type"] == proper_ty_l]
        df2_l.reset_index(drop= True, inplace= True)


        differ_max_min = df2_l['price'].max() - df2_l['price'].min()

        # Price range strings for selection
        val_30 = f"{df2_l['price'].min()} to {df2_l['price'].min() + differ_max_min * 0.30} (30% of the Value)"
        val_60 = f"{df2_l['price'].min() + differ_max_min * 0.30} to {df2_l['price'].min() + differ_max_min * 0.60} (30% to 60% of the Value)"
        val_100 = f"{df2_l['price'].min() + differ_max_min * 0.60} to {df2_l['price'].max()} (60% to 100% of the Value)"

        # Radio selection
        val_sel = st.radio("Select the Price Range", [val_30, val_60, val_100])

        # Function to select DataFrame
        def select_the_df(sel_val):
            min_price = df2_l['price'].min()
            if sel_val == val_30:
                df_val = df2_l[df2_l["price"] <= min_price + differ_max_min * 0.30]
            elif sel_val == val_60:
                df_val = df2_l[(df2_l["price"] > min_price + differ_max_min * 0.30) &
                            (df2_l["price"] <= min_price + differ_max_min * 0.60)]
            elif sel_val == val_100:
                df_val = df2_l[df2_l["price"] > min_price + differ_max_min * 0.60]
            else:
                df_val = pd.DataFrame()  # Return empty if no match
            return df_val.reset_index(drop=True)

        # Get the filtered DataFrame
        df_val_sel = select_the_df(val_sel)
        st.dataframe(df_val_sel)

        # Drop only the columns that exist to avoid errors
        drop_cols = ["listing_url","name", "property_type","room_type", "bed_type",
                    "cancellation_policy","images","host_url","host_name", "host_location",
                    "host_response_time", "host_thumbnail_url", "host_response_rate",
                    "host_is_superhost","host_has_profile_pic", "host_picture_url",
                    "host_neighbourhood", "host_identity_verified","host_verifications",
                    "street", "suburb", "government_area", "market", "country",
                    "country_code","location_type","is_location_exact","amenities"]

        df_val_sel_corr = df_val_sel.drop(columns=[col for col in drop_cols if col in df_val_sel.columns], errors='ignore').corr()
        st.dataframe(df_val_sel_corr)

        # Grouping and bar plot
        if not df_val_sel.empty:
            df_val_sel_gr = df_val_sel.groupby("accommodates")[["cleaning_fee","bedrooms","beds","extra_people"]].sum().reset_index()
            fig_1 = px.bar(df_val_sel_gr, x="accommodates", y=["cleaning_fee", "bedrooms", "beds"],
                        title="ACCOMMODATES", hover_data="extra_people", barmode='group',
                        color_discrete_sequence=px.colors.sequential.Rainbow_r, width=1000)
            st.plotly_chart(fig_1)

            # Room type filter and plots
            room_ty_l = st.selectbox("Select the Room_Type_l", df_val_sel["room_type"].unique())
            df_val_sel_rt = df_val_sel[df_val_sel["room_type"] == room_ty_l]

            if not df_val_sel_rt.empty:
                fig_2 = px.bar(df_val_sel_rt, x=["street", "host_location", "host_neighbourhood"], y="market",
                            title="MARKET", hover_data=["name", "host_name", "market"],
                            barmode='group', orientation='h', color_discrete_sequence=px.colors.sequential.Rainbow_r,
                            width=1000)
                st.plotly_chart(fig_2)

                fig_3 = px.bar(df_val_sel_rt, x="government_area",
                            y=["host_is_superhost", "host_neighbourhood", "cancellation_policy"],
                            title="GOVERNMENT_AREA", hover_data=["guests_included", "location_type"],
                            barmode='group', color_discrete_sequence=px.colors.sequential.Rainbow_r,
                            width=1000)
                st.plotly_chart(fig_3)


    with tab4:

        st.title("GEOSPATIAL VISUALIZATION")
        st.write("")

        fig_4 = px.scatter_mapbox(df, lat='latitude', lon='longitude', color='price', size='accommodates',
                        color_continuous_scale= "rainbow",hover_name='name',range_color=(0,49000), mapbox_style="carto-positron",
                        zoom=1)
        fig_4.update_layout(width=1150,height=800,title='Geospatial Distribution of Listings')
        st.plotly_chart(fig_4)   


    with tab5:

        country_t= st.selectbox("Select the Country_t",df["country"].unique())

        df1_t= df[df["country"] == country_t]

        property_ty_t= st.selectbox("Select the Property_type_t",df1_t["property_type"].unique())

        df2_t= df1_t[df1_t["property_type"] == property_ty_t]
        df2_t.reset_index(drop= True, inplace= True)

        df2_t_sorted= df2_t.sort_values(by="price")
        df2_t_sorted.reset_index(drop= True, inplace= True)


        df_price= pd.DataFrame(df2_t_sorted.groupby("host_neighbourhood")["price"].agg(["sum","mean"]))
        df_price.reset_index(inplace= True)
        df_price.columns= ["host_neighbourhood", "Total_price", "Avarage_price"]
        
        col1, col2= st.columns(2)

        with col1:
            
            fig_price= px.bar(df_price, x= "Total_price", y= "host_neighbourhood", orientation='h',
                            title= "PRICE BASED ON HOST_NEIGHBOURHOOD", width= 600, height= 800)
            st.plotly_chart(fig_price)

        with col2:

            fig_price_2= px.bar(df_price, x= "Avarage_price", y= "host_neighbourhood", orientation='h',
                                title= "AVERAGE PRICE BASED ON HOST_NEIGHBOURHOOD",width= 600, height= 800)
            st.plotly_chart(fig_price_2)

        col1, col2= st.columns(2)

        with col1:

            df_price_1= pd.DataFrame(df2_t_sorted.groupby("host_location")["price"].agg(["sum","mean"]))
            df_price_1.reset_index(inplace= True)
            df_price_1.columns= ["host_location", "Total_price", "Avarage_price"]
            
            fig_price_3= px.bar(df_price_1, x= "Total_price", y= "host_location", orientation='h',
                                width= 600,height= 800,color_discrete_sequence=px.colors.sequential.Bluered_r,
                                title= "PRICE BASED ON HOST_LOCATION")
            st.plotly_chart(fig_price_3)

        with col2:

            fig_price_4= px.bar(df_price_1, x= "Avarage_price", y= "host_location", orientation='h',
                                width= 600, height= 800,color_discrete_sequence=px.colors.sequential.Bluered_r,
                                title= "AVERAGE PRICE BASED ON HOST_LOCATION")
            st.plotly_chart(fig_price_4)


        room_type_t= st.selectbox("Select the Room_Type_t",df2_t_sorted["room_type"].unique())

        df3_t= df2_t_sorted[df2_t_sorted["room_type"] == room_type_t]

        df3_t_sorted_price= df3_t.sort_values(by= "price")

        df3_t_sorted_price.reset_index(drop= True, inplace = True)

        df3_top_50_price= df3_t_sorted_price.head(100)

        fig_top_50_price_1= px.bar(df3_top_50_price, x= "name",  y= "price" ,color= "price",
                                 color_continuous_scale= "rainbow",
                                range_color=(0,df3_top_50_price["price"].max()),
                                title= "MINIMUM_NIGHTS MAXIMUM_NIGHTS AND ACCOMMODATES",
                                width=1200, height= 800,
                                hover_data= ["minimum_nights","maximum_nights","accommodates"])
        
        st.plotly_chart(fig_top_50_price_1)

        fig_top_50_price_2= px.bar(df3_top_50_price, x= "name",  y= "price",color= "price",
                                 color_continuous_scale= "greens",
                                 title= "BEDROOMS, BEDS, ACCOMMODATES AND BED_TYPE",
                                range_color=(0,df3_top_50_price["price"].max()),
                                width=1200, height= 800,
                                hover_data= ["accommodates","bedrooms","beds","bed_type"])

        st.plotly_chart(fig_top_50_price_2)



if select == "About":
    st.header("ABOUT THIS PROJECT")

    st.subheader(":orange[1. Data Collection:]")

    st.write('''***Gather data from Airbnb's public API or other available sources.
        Collect information on listings, hosts, reviews, pricing, and location data.***''')
    
    st.subheader(":orange[2. Data Cleaning and Preprocessing:]")

    st.write('''***Clean and preprocess the data to handle missing values, outliers, and ensure data quality.
        Convert data types, handle duplicates, and standardize formats.***''')
    
    st.subheader(":orange[3. Exploratory Data Analysis (EDA):]")

    st.write('''***Conduct exploratory data analysis to understand the distribution and patterns in the data.
        Explore relationships between variables and identify potential insights.***''')
    
    st.subheader(":orange[4. Visualization:]")

    st.write('''***Create visualizations to represent key metrics and trends.
        Use charts, graphs, and maps to convey information effectively.
        Consider using tools like Matplotlib, Seaborn, or Plotly for visualizations.***''')
    
    st.subheader(":orange[5. Geospatial Analysis:]")

    st.write('''***Utilize geospatial analysis to understand the geographical distribution of listings.
        Map out popular areas, analyze neighborhood characteristics, and visualize pricing variations.***''')
