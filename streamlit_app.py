import streamlit as st
import requests
from datetime import datetime
import time

# Page configuration
st.set_page_config(
    page_title="MovieFlix - Smart Recommendations",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for modern styling
st.markdown("""
<style>
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    body {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Landing Page Styles */
    .landing-container {
        text-align: center;
        padding: 120px 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        min-height: 100vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
    }
    
    .landing-header {
        font-size: 72px;
        font-weight: bold;
        margin-bottom: 20px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        animation: fadeIn 1s ease-in;
    }
    
    .landing-subtitle {
        font-size: 28px;
        margin-bottom: 30px;
        opacity: 0.95;
        font-weight: 300;
        letter-spacing: 0.5px;
    }
    
    .landing-description {
        font-size: 18px;
        max-width: 600px;
        margin: 0 auto 60px;
        line-height: 1.8;
        opacity: 0.9;
    }
    
    .cta-button-wrapper {
        margin-top: 40px;
    }
    
    /* Search Page Styles */
    .search-container {
        background: white;
        padding: 30px;
        border-radius: 15px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        margin: 20px 0;
    }
    
    .search-header {
        color: #667eea;
        font-size: 32px;
        font-weight: bold;
        margin-bottom: 20px;
    }
    
    .movie-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 20px;
        border-radius: 12px;
        margin: 15px 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        transition: transform 0.3s ease;
    }
    
    .movie-card:hover {
        transform: translateX(5px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.3);
    }
    
    .movie-title {
        color: #667eea;
        font-size: 20px;
        font-weight: bold;
        margin-bottom: 8px;
    }
    
    .movie-info {
        color: #555;
        font-size: 14px;
        line-height: 1.6;
    }
    
    .rating-badge {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 5px 12px;
        border-radius: 20px;
        font-weight: bold;
        display: inline-block;
        margin: 5px 0;
    }
    
    .recommendation-card {
        background: linear-gradient(135deg, #e0f7ff 0%, #f0e6ff 100%);
        padding: 18px;
        border-radius: 12px;
        margin: 12px 0;
        border-left: 5px solid #667eea;
        box-shadow: 0 3px 10px rgba(102, 126, 234, 0.2);
        transition: transform 0.3s ease;
    }
    
    .recommendation-card:hover {
        transform: translateX(8px);
    }
    
    .rec-number {
        background: #667eea;
        color: white;
        width: 30px;
        height: 30px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: bold;
        margin-right: 10px;
    }
    
    .rec-title {
        color: #667eea;
        font-size: 16px;
        font-weight: bold;
        margin: 8px 0;
    }
    
    .rec-info {
        color: #666;
        font-size: 13px;
        margin: 5px 0;
    }
    
    .success-banner {
        background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
        color: white;
        padding: 15px;
        border-radius: 10px;
        margin: 15px 0;
        font-weight: bold;
    }
    
    .error-banner {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        color: #333;
        padding: 15px;
        border-radius: 10px;
        margin: 15px 0;
        font-weight: bold;
    }
    
    .info-banner {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        color: #333;
        padding: 15px;
        border-radius: 10px;
        margin: 15px 0;
        font-weight: bold;
    }
    
    .top-movies-section {
        background: white;
        padding: 30px;
        border-radius: 15px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        margin: 20px 0;
    }
    
    .section-title {
        color: #667eea;
        font-size: 28px;
        font-weight: bold;
        margin-bottom: 20px;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    
    .sidebar-header {
        color: #667eea;
        font-size: 20px;
        font-weight: bold;
    }
    
    .footer {
        text-align: center;
        color: #999;
        padding: 20px;
        font-size: 12px;
        margin-top: 40px;
    }
    
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: scale(1.02);
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
    }
    
    .stSlider > div > div > div > input {
        accent-color: #667eea;
    }
    
    .stTextInput > div > div > input {
        border-radius: 8px;
        border: 2px solid #667eea;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'page' not in st.session_state:
    st.session_state.page = 'landing'
if 'selected_movie' not in st.session_state:
    st.session_state.selected_movie = None
if 'search_results' not in st.session_state:
    st.session_state.search_results = []
if 'recommendations' not in st.session_state:
    st.session_state.recommendations = None
if 'top_movies' not in st.session_state:
    st.session_state.top_movies = None

API_BASE_URL = "http://127.0.0.1:5000"

# Landing Page - Clean and Simple
def show_landing_page():
    st.markdown("""
    <div class="landing-container">
        <div class="landing-header">🎬 MovieFlix</div>
        <div class="landing-subtitle">Discover Your Next Favorite Movie</div>
        <div class="landing-description">
            Experience AI-powered movie recommendations using advanced machine learning algorithms. 
            Search for any movie and get personalized suggestions based on your preferences.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # CTA Button
    col1, col2, col3 = st.columns(3)
    with col2:
        if st.button("🚀 Start Exploring", use_container_width=True, key="get_started"):
            st.session_state.page = 'search'
            st.rerun()

# Search Page
def show_search_page():
    st.markdown("""
    <div class="search-container">
        <div class="search-header">🎬 Find Your Next Favorite Movie</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar Controls
    with st.sidebar:
        st.markdown('<div class="sidebar-header">⚙️ Controls</div>', unsafe_allow_html=True)
        
        movie_title = st.text_input(
            "Search for a movie:",
            placeholder="e.g., Toy Story, Avatar, Inception",
            key="search_input"
        )
        
        num_recommendations = st.slider(
            "Number of Recommendations",
            min_value=1,
            max_value=20,
            value=5
        )
        
        search_button = st.button("🔍 Search", use_container_width=True, key="search_btn")
        
        st.divider()
        
        if st.button("📊 Top Rated Movies", use_container_width=True, key="top_movies_btn"):
            try:
                with st.spinner("Loading top movies..."):
                    response = requests.get(f"{API_BASE_URL}/api/top-movies?n=10", timeout=10)
                if response.status_code == 200:
                    st.session_state.top_movies = response.json()
                else:
                    st.error("Error fetching top movies")
            except Exception as e:
                st.error(f"Connection error: {str(e)}")
        
        st.divider()
        
        if st.button("🏥 API Health", use_container_width=True, key="health_btn"):
            try:
                response = requests.get(f"{API_BASE_URL}/api/health", timeout=5)
                if response.status_code == 200:
                    st.success("✅ API is healthy!")
                else:
                    st.error("❌ API error")
            except Exception as e:
                st.error(f"❌ Cannot connect to API")
        
        st.divider()
        
        if st.button("🏠 Back to Home", use_container_width=True, key="home_btn"):
            st.session_state.page = 'landing'
            st.rerun()
    
    # Main Content
    if search_button and movie_title:
        try:
            with st.spinner("🔍 Searching for movies..."):
                response = requests.get(f"{API_BASE_URL}/api/search?q={movie_title}", timeout=10)
            
            if response.status_code == 200:
                results = response.json()
                st.session_state.search_results = results
                
                if results:
                    st.markdown(f'<div class="success-banner">✅ Found {len(results)} movie(s)</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="info-banner">ℹ️ No movies found. Try a different search.</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="error-banner">❌ Error searching movies</div>', unsafe_allow_html=True)
        
        except requests.exceptions.ConnectionError:
            st.markdown(f'<div class="error-banner">❌ Cannot connect to API. Make sure Flask is running on http://127.0.0.1:5000</div>', unsafe_allow_html=True)
        except Exception as e:
            st.markdown(f'<div class="error-banner">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
    
    # Display Search Results
    if st.session_state.search_results:
        st.markdown('<div class="search-header">Search Results</div>', unsafe_allow_html=True)
        
        for idx, movie in enumerate(st.session_state.search_results):
            col1, col2 = st.columns([4, 1])
            
            with col1:
                st.markdown(f"""
                <div class="movie-card">
                    <div class="movie-title">📽️ {movie['title']}</div>
                    <div class="movie-info">
                        <b>Movie ID:</b> {movie['movieId']}<br/>
                        <span class="rating-badge">⭐ {movie['avg_rating']:.2f}</span><br/>
                        <b>Genres:</b> {movie['genres']}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                if st.button("👍 Recommend", key=f"btn_{movie['movieId']}", use_container_width=True):
                    st.session_state.selected_movie = movie
                    st.rerun()
    
    # Display Recommendations
    if st.session_state.selected_movie:
        selected = st.session_state.selected_movie
        
        st.divider()
        st.markdown(f'<div class="search-header">💡 Movies Similar to: {selected["title"]}</div>', unsafe_allow_html=True)
        
        try:
            with st.spinner(f"🎬 Finding movies similar to '{selected['title']}'..."):
                response = requests.get(
                    f"{API_BASE_URL}/api/recommend/{selected['movieId']}?n={num_recommendations}",
                    timeout=15
                )
            
            if response.status_code == 200:
                rec_data = response.json()
                
                if 'error' not in rec_data:
                    recommendations = rec_data.get('recommendations', [])
                    
                    if recommendations:
                        st.markdown(f'<div class="success-banner">✅ Found {len(recommendations)} recommendations</div>', unsafe_allow_html=True)
                        
                        for idx, rec in enumerate(recommendations, 1):
                            st.markdown(f"""
                            <div class="recommendation-card">
                                <div style="display: flex; align-items: start;">
                                    <span class="rec-number">{idx}</span>
                                    <div style="flex: 1;">
                                        <div class="rec-title">{rec['title']}</div>
                                        <div class="rec-info">
                                            <b>Movie ID:</b> {rec['movieId']}<br/>
                                            <b>Rating:</b> ⭐ {rec['avg_rating']:.2f} ({int(rec['rating_count'])} ratings)<br/>
                                            <b>Genres:</b> {rec['genres']}
                                        </div>
                                    </div>
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div class="info-banner">ℹ️ No recommendations found for this movie</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="error-banner">❌ Error: {rec_data["error"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="error-banner">❌ API Error: Status {response.status_code}</div>', unsafe_allow_html=True)
        
        except requests.exceptions.Timeout:
            st.markdown(f'<div class="error-banner">❌ Request timed out</div>', unsafe_allow_html=True)
        except requests.exceptions.ConnectionError:
            st.markdown(f'<div class="error-banner">❌ Cannot connect to API</div>', unsafe_allow_html=True)
        except Exception as e:
            st.markdown(f'<div class="error-banner">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 4])
        with col1:
            if st.button("🔄 Clear", use_container_width=True, key="clear_btn"):
                st.session_state.selected_movie = None
                st.rerun()
    
    # Display Top Movies
    if st.session_state.top_movies:
        st.divider()
        st.markdown('<div class="top-movies-section"><div class="section-title">⭐ Top Rated Movies</div>', unsafe_allow_html=True)
        
        for idx, movie in enumerate(st.session_state.top_movies, 1):
            st.markdown(f"""
            <div class="recommendation-card">
                <div style="display: flex; align-items: start;">
                    <span class="rec-number">{idx}</span>
                    <div style="flex: 1;">
                        <div class="rec-title">{movie['title']}</div>
                        <div class="rec-info">
                            <b>Rating:</b> ⭐ {movie['avg_rating']:.2f} ({int(movie['rating_count'])} ratings)<br/>
                            <b>Genres:</b> {movie['genres']}
                        </div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)

# Main App Logic
if st.session_state.page == 'landing':
    show_landing_page()
else:
    show_search_page()

# Footer
st.markdown("""
<div class="footer">
    <p>MovieFlix © 2025 | Powered by PCA & KNN | Built with Streamlit</p>
</div>
""", unsafe_allow_html=True)