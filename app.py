from datetime import time
import secrets
from flask import Flask, render_template, redirect, url_for, request, session
from flask_sqlalchemy import SQLAlchemy
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

app.secret_key = app.config.get('SECRET_KEY') or secrets.token_hex(32)

# 初始化数据库对象
from models import User, Course, CourseEnrollment, Activity, Submission, Grade, Notification, SystemLog
from models.user import db
from werkzeug.security import generate_password_hash

db.init_app(app)


def seed_default_data():
    """如果数据库为空，自动插入默认教师和课程，避免项目启动后页面空白。"""
    try:
        if User.query.first() is None:
            teacher = User(
                username='teacher',
                password_hash=generate_password_hash('teacher123'),
                role='teacher',
                email='teacher@example.com'
            )
            student = User(
                username='student',
                password_hash=generate_password_hash('student123'),
                role='student',
                email='student@example.com'
            )
            db.session.add_all([teacher, student])
            db.session.commit()

        if Course.query.first() is None:
            teacher_user = User.query.filter_by(username='teacher').first()
            if teacher_user:
                course = Course(
                    name='Python Programming',
                    description='Introduction to Python programming.',
                    teacher_id=teacher_user.id,
                    credit=3,
                    capacity=50,
                    day_of_week='Mon',
                    start_time=time(8),
                    end_time=time(11)
                )
                db.session.add(course)
                db.session.commit()
    except Exception as exc:
        db.session.rollback()
        print(f"Seed data initialization failed: {exc}")


with app.app_context():
    db.create_all()
    seed_default_data()

# 注册auth蓝图
from routes.auth import auth_bp
app.register_blueprint(auth_bp)
from routes.course import course_bp
app.register_blueprint(course_bp)
from routes.activity import activity_bp
app.register_blueprint(activity_bp)
from routes.admin import admin_bp
app.register_blueprint(admin_bp)

# 路由：登录和注册页面
@app.route('/login')
def login_page():
    return render_template('login.html')

@app.route('/register')
def register_page():
    return render_template('register.html')

# 跳转后的角色首页（占位页面）
@app.route('/student_home')
def student_home():
    from flask import session
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('login_page'))
    
    user = User.query.get(user_id)
    if not user:
        return redirect(url_for('login_page'))
    
    return render_template('student_home.html', 
                         username=user.username,
                         user_id=user.id,
                         email=user.email or '未设置',
                         role=user.role)

@app.route('/teacher_home')
def teacher_home():
    user_id = session.get('user_id')
    username = session.get('username', 'Teacher')
    
    user = User.query.get(user_id) if user_id else None
    email = user.email if user else 'N/A'
    
    return render_template('teacher_home.html', 
                         username=username, 
                         user_id=user_id, 
                         email=email)

@app.route('/admin_home')
def admin_home():
    user_id = session.get('user_id')
    if not user_id:
        return redirect('/login')
    
    user = User.query.get(user_id)
    if not user or user.role != 'admin':
        return redirect('/login')
    
    return render_template('admin_home.html')

@app.route('/')
def index():
    return redirect('/login')

if __name__ == '__main__':
    app.run()
