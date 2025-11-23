import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="FAT 500L Timetable - FUTA",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful UI/UX
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 0;
    }
    
    .stApp {
        background-color: #f8fafc;
    }
    
    .header-container {
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
        padding: 40px 20px;
        border-radius: 0 0 30px 30px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        margin-bottom: 30px;
        text-align: center;
        color: white;
    }
    
    .header-title {
        font-size: 3em;
        font-weight: 800;
        margin-bottom: 10px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .header-subtitle {
        font-size: 1.3em;
        opacity: 0.95;
        margin-bottom: 5px;
    }
    
    .header-info {
        font-size: 1em;
        opacity: 0.85;
    }
    
    .day-section {
        background: white;
        padding: 25px;
        border-radius: 20px;
        box-shadow: 0 8px 16px rgba(0,0,0,0.1);
        margin: 20px 0;
        border-top: 5px solid #3b82f6;
    }
    
    .day-header {
        font-size: 2em;
        font-weight: 800;
        color: #1e40af;
        margin-bottom: 20px;
        display: flex;
        align-items: center;
        gap: 15px;
    }
    
    .course-card {
        background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
        padding: 20px;
        border-radius: 15px;
        margin: 15px 0;
        border-left: 6px solid #3b82f6;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
    }
    
    .course-card:hover {
        transform: translateX(10px);
        box-shadow: 0 8px 16px rgba(59,130,246,0.3);
    }
    
    .course-title {
        font-size: 1.5em;
        font-weight: 700;
        color: #1e40af;
        margin-bottom: 15px;
    }
    
    .course-type {
        display: inline-block;
        background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%);
        color: white;
        padding: 6px 15px;
        border-radius: 20px;
        font-size: 0.85em;
        font-weight: 600;
        margin-left: 10px;
    }
    
    .info-row {
        display: flex;
        flex-wrap: wrap;
        gap: 15px;
        margin-top: 15px;
    }
    
    .info-badge {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 10px 18px;
        border-radius: 25px;
        font-weight: 600;
        font-size: 0.95em;
    }
    
    .time-badge {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
    }
    
    .venue-badge {
        background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
        color: white;
    }
    
    .stat-container {
        background: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        text-align: center;
        margin: 10px 0;
    }
    
    .stat-number {
        font-size: 2.5em;
        font-weight: 800;
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .stat-label {
        font-size: 0.9em;
        color: #64748b;
        margin-top: 5px;
    }
    
    .no-class {
        text-align: center;
        padding: 40px;
        color: #94a3b8;
        font-size: 1.2em;
    }
    
    .grid-table {
        background: white;
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 8px 16px rgba(0,0,0,0.1);
    }
    
    .stDataFrame {
        border: none !important;
    }
    
    .download-section {
        background: white;
        padding: 30px;
        border-radius: 20px;
        box-shadow: 0 8px 16px rgba(0,0,0,0.1);
        margin-top: 30px;
    }
    </style>
""", unsafe_allow_html=True)

# Timetable data (from your extraction)
timetable_data = {
    'Monday': [
        {
            'course': 'FAT 511',
            'type': 'Lecture',
            'venue': 'OBANLA LAB',
            'time': '11:00 AM - 1:00 PM'
        },
        {
            'course': 'FAT 511',
            'type': 'Practical',
            'venue': 'FISH FARM LAB',
            'time': '2:00 PM - 4:00 PM'
        }
    ],
    'Tuesday': [
        {
            'course': 'FAT 507',
            'type': 'Lecture',
            'venue': 'NEEDS 3-IN-1 LT1',
            'time': '7:00 AM - 9:00 AM'
        },
        {
            'course': 'FAT 503',
            'type': 'Lecture',
            'venue': 'NEEDS 3-IN-1 LT1',
            'time': '9:00 AM - 11:00 AM'
        },
        {
            'course': 'FAT 505',
            'type': 'Lecture',
            'venue': 'NEEDS 3-IN-1 LT1',
            'time': '11:00 AM - 1:00 PM'
        }
    ],
    'Wednesday': [],
    'Thursday': [
        {
            'course': 'FAT 501',
            'type': 'Lecture',
            'venue': 'OBANLA LAB',
            'time': '3:00 PM - 7:00 PM'
        },
        {
            'course': 'FAT 509',
            'type': 'Lecture',
            'venue': 'NEEDS 3-IN-1 LT1',
            'time': '4:00 PM - 7:00 PM'
        }
    ],
    'Friday': [
        {
            'course': 'FAT 505',
            'type': 'Lecture',
            'venue': 'TBD',
            'time': '10:00 AM - 12:00 PM'
        },
        {
            'course': 'FAT 511',
            'type': 'Lecture',
            'venue': 'NEEDS 3-IN-1 LT1',
            'time': '11:00 AM - 12:00 PM'
        }
    ]
}

# Day emojis
day_emojis = {
    'Monday': '📘',
    'Tuesday': '📗',
    'Wednesday': '📙',
    'Thursday': '📕',
    'Friday': '📓'
}

# Header
st.markdown("""
    <div class="header-container">
        <div class="header-title">🎓 FAT 500L TIMETABLE</div>
        <div class="header-subtitle">Department of Fisheries and Aquaculture Technology</div>
        <div class="header-info">First Semester 2025/2026 | Federal University of Technology, Akure</div>
    </div>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown("## 📊 Quick Statistics")

# Calculate stats
total_courses = len(set([c['course'] for day in timetable_data.values() for c in day]))
total_classes = sum([len(classes) for classes in timetable_data.values()])
total_practicals = sum([1 for day in timetable_data.values() for c in day if c['type'] == 'Practical'])
total_lectures = total_classes - total_practicals

col1, col2 = st.sidebar.columns(2)
with col1:
    st.markdown(f"""
        <div class="stat-container">
            <div class="stat-number">{total_courses}</div>
            <div class="stat-label">Courses</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="stat-container">
            <div class="stat-number">{total_classes}</div>
            <div class="stat-label">Classes</div>
        </div>
    """, unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.markdown("## 🎯 View Options")

view_mode = st.sidebar.radio(
    "Select View",
    ["📅 Weekly View", "📋 By Day", "📊 Grid View", "📖 By Course"],
    label_visibility="collapsed"
)

if view_mode == "📋 By Day":
    selected_day = st.sidebar.selectbox("Select Day", list(timetable_data.keys()))

# Main content
if view_mode == "📅 Weekly View":
    st.markdown("## 📅 Weekly Schedule")
    
    for day, classes in timetable_data.items():
        st.markdown(f"""
            <div class="day-section">
                <div class="day-header">
                    {day_emojis[day]} {day}
                </div>
        """, unsafe_allow_html=True)
        
        if classes:
            for course in classes:
                st.markdown(f"""
                    <div class="course-card">
                        <div class="course-title">
                            {course['course']}
                            <span class="course-type">{course['type']}</span>
                        </div>
                        <div class="info-row">
                            <div class="info-badge time-badge">
                                ⏰ {course['time']}
                            </div>
                            <div class="info-badge venue-badge">
                                📍 {course['venue']}
                            </div>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<div class="no-class">🎉 No classes scheduled</div>', unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)

elif view_mode == "📋 By Day":
    st.markdown(f"## {day_emojis[selected_day]} {selected_day}'s Schedule")
    
    classes = timetable_data[selected_day]
    
    if classes:
        for course in classes:
            st.markdown(f"""
                <div class="course-card">
                    <div class="course-title">
                        {course['course']}
                        <span class="course-type">{course['type']}</span>
                    </div>
                    <div class="info-row">
                        <div class="info-badge time-badge">
                            ⏰ {course['time']}
                        </div>
                        <div class="info-badge venue-badge">
                            📍 {course['venue']}
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown('<div class="no-class">🎉 No classes scheduled for this day</div>', unsafe_allow_html=True)

elif view_mode == "📊 Grid View":
    st.markdown("## 📊 Weekly Timetable Grid")
    
    # Create grid data
    grid_data = []
    for day, classes in timetable_data.items():
        if classes:
            for course in classes:
                grid_data.append({
                    'Day': day,
                    'Course': course['course'],
                    'Type': course['type'],
                    'Time': course['time'],
                    'Venue': course['venue']
                })
    
    df = pd.DataFrame(grid_data)
    
    st.markdown('<div class="grid-table">', unsafe_allow_html=True)
    st.dataframe(
        df,
        use_container_width=True,
        height=500,
        hide_index=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

else:  # By Course
    st.markdown("## 📖 Courses Overview")
    
    # Group by course
    courses_dict = {}
    for day, classes in timetable_data.items():
        for course in classes:
            course_code = course['course']
            if course_code not in courses_dict:
                courses_dict[course_code] = []
            courses_dict[course_code].append({
                'day': day,
                'time': course['time'],
                'venue': course['venue'],
                'type': course['type']
            })
    
    for course_code in sorted(courses_dict.keys()):
        st.markdown(f"""
            <div class="day-section">
                <div class="day-header">📖 {course_code}</div>
        """, unsafe_allow_html=True)
        
        for session in courses_dict[course_code]:
            st.markdown(f"""
                <div class="course-card">
                    <div class="course-title">
                        {session['day']}
                        <span class="course-type">{session['type']}</span>
                    </div>
                    <div class="info-row">
                        <div class="info-badge time-badge">
                            ⏰ {session['time']}
                        </div>
                        <div class="info-badge venue-badge">
                            📍 {session['venue']}
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)

# Download section
st.markdown("""
    <div class="download-section">
        <h2 style="text-align: center; color: #1e40af; margin-bottom: 20px;">💾 Download Timetable</h2>
    </div>
""", unsafe_allow_html=True)

# Create downloadable data
download_data = []
for day, classes in timetable_data.items():
    for course in classes:
        download_data.append({
            'Day': day,
            'Course': course['course'],
            'Type': course['type'],
            'Time': course['time'],
            'Venue': course['venue']
        })

df_download = pd.DataFrame(download_data)

col1, col2, col3 = st.columns(3)

with col1:
    csv = df_download.to_csv(index=False)
    st.download_button(
        label="📥 Download CSV",
        data=csv,
        file_name="FAT_500L_Timetable.csv",
        mime="text/csv",
        use_container_width=True
    )

with col2:
    json_data = df_download.to_json(orient='records', indent=2)
    st.download_button(
        label="📥 Download JSON",
        data=json_data,
        file_name="FAT_500L_Timetable.json",
        mime="application/json",
        use_container_width=True
    )

with col3:
    # Create a formatted text version
    text_output = "FAT 500L TIMETABLE - FIRST SEMESTER 2025/2026\n"
    text_output += "=" * 60 + "\n\n"
    for day, classes in timetable_data.items():
        text_output += f"{day.upper()}\n"
        text_output += "-" * 60 + "\n"
        if classes:
            for course in classes:
                text_output += f"Course: {course['course']} ({course['type']})\n"
                text_output += f"Time: {course['time']}\n"
                text_output += f"Venue: {course['venue']}\n\n"
        else:
            text_output += "No classes\n\n"
    
    st.download_button(
        label="📥 Download TXT",
        data=text_output,
        file_name="FAT_500L_Timetable.txt",
        mime="text/plain",
        use_container_width=True
    )

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #64748b; padding: 30px;'>
        <p style='font-size: 1.2em; font-weight: 700; color: #1e40af;'>🎓 Federal University of Technology, Akure</p>
        <p style='font-size: 1em; margin: 10px 0;'>Department of Fisheries and Aquaculture Technology</p>
        <p style='font-size: 0.9em; color: #94a3b8;'>500 Level | First Semester 2025/2026</p>
        <p style='font-size: 0.85em; margin-top: 20px; color: #cbd5e1;'>Made with ❤️ for FAT Students</p>
    </div>
""", unsafe_allow_html=True)
