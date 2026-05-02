
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from typing import cast
from datetime import datetime
from sqlalchemy import case
from sqlalchemy.orm import joinedload
import os

app = Flask(__name__)

# ===== keep existing demo endpoints/data (search/category) if any =====
@app.route("/api/search")
@app.route("/search")
def search():
    q = (request.args.get("q") or "").strip()
    if not q:
        return jsonify(results=[])
    # Ищем в базе данных по курсам
    courses = Course.query.filter(
        db.or_(
            Course.title.ilike(f'%{q}%'),
            Course.description.ilike(f'%{q}%')
        )
    ).limit(10).all()
    results = [{"title": c.title, "id": c.id, "url": f"/purchase"} for c in courses]
    return jsonify(results=results)

@app.route("/category/<slug>")
def category(slug):
    # Старая функция для обратной совместимости, теперь курсы в БД
    items = []
    return jsonify(title=slug, items=items)

# ===== NEW: auth + db =====
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY','dev-secret-key')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager(app)
# Assign login view name via setattr to avoid Pylance attribute type-check issues
setattr(login_manager, 'login_view', 'login')

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    name = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(32), nullable=False, default='student')  # student/employee/admin
    password_hash = db.Column(db.String(255), nullable=False)
    def set_password(self, pw): self.password_hash = generate_password_hash(pw, method='pbkdf2:sha256', salt_length=16)
    def check_password(self, pw): return check_password_hash(self.password_hash, pw)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(64))
    city = db.Column(db.String(64))
    notes = db.Column(db.Text)
    is_deleted = db.Column(db.Boolean, default=False)  # Флаг для корзины

# Промежуточная таблица для связи many-to-many между Teacher и Course
teacher_courses = db.Table('teacher_courses',
    db.Column('teacher_id', db.Integer, db.ForeignKey('teacher.id'), primary_key=True),
    db.Column('course_id', db.Integer, db.ForeignKey('course.id'), primary_key=True)
)

class Teacher(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    specialty = db.Column(db.String(120))
    phone = db.Column(db.String(64))
    email = db.Column(db.String(120))
    bio = db.Column(db.Text)
    photo_url = db.Column(db.String(255))
    workplace = db.Column(db.String(255))  # Место работы
    education = db.Column(db.Text)  # Образование
    experience = db.Column(db.String(255))  # Опыт работы
    password_hash = db.Column(db.String(255))  # Пароль (хешированный)
    is_deleted = db.Column(db.Boolean, default=False)  # Флаг для корзины
    # Связь many-to-many с курсами
    courses = db.relationship('Course', secondary=teacher_courses, backref=db.backref('teachers', lazy='dynamic'))
    def set_password(self, pw): 
        if pw:
            self.password_hash = generate_password_hash(pw, method='pbkdf2:sha256', salt_length=16)
    def check_password(self, pw): 
        if not self.password_hash or not pw:
            return False
        return check_password_hash(self.password_hash, pw)

class Curator(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(64))
    city = db.Column(db.String(64))
    email = db.Column(db.String(120))  # Email для куратора
    password_hash = db.Column(db.String(255))  # Пароль (хешированный)
    is_deleted = db.Column(db.Boolean, default=False)  # Флаг для корзины
    def set_password(self, pw): 
        if pw:
            self.password_hash = generate_password_hash(pw, method='pbkdf2:sha256', salt_length=16)
    def check_password(self, pw): 
        if not self.password_hash or not pw:
            return False
        return check_password_hash(self.password_hash, pw)

class Abonement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_name = db.Column(db.String(120), nullable=False)
    course_name = db.Column(db.String(120), nullable=False)
    lessons_total = db.Column(db.Integer, default=48)
    lessons_left = db.Column(db.Integer, default=48)
    status = db.Column(db.String(32), default='active')

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text)
    level = db.Column(db.String(64))
    language = db.Column(db.String(32))
    modality = db.Column(db.String(32))
    price = db.Column(db.Float, default=0.0)
    duration_weeks = db.Column(db.Integer, default=12)
    duration_months = db.Column(db.Integer, default=1)  # Длительность курса в месяцах
    age_from = db.Column(db.Integer, default=10)
    image_url = db.Column(db.String(255))
    teacher_id = db.Column(db.Integer, db.ForeignKey('teacher.id'))
    teacher = db.relationship('Teacher', foreign_keys=[teacher_id], backref='assigned_courses')
    is_deleted = db.Column(db.Boolean, default=False)  # Флаг для корзины

class Group(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    course = db.relationship('Course', backref='groups')
    teacher_id = db.Column(db.Integer, db.ForeignKey('teacher.id'))
    teacher = db.relationship('Teacher', backref='groups')
    schedule = db.Column(db.String(200))
    max_students = db.Column(db.Integer, default=12)
    current_students = db.Column(db.Integer, default=0)
    lessons_per_week = db.Column(db.Integer, default=1)  # Количество занятий в неделю (1-7)
    selected_days = db.Column(db.String(200))  # JSON строка с выбранными днями недели
    is_deleted = db.Column(db.Boolean, default=False)  # Флаг для корзины

class AbonementType(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    lessons_count = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)
    duration_months = db.Column(db.Integer, default=1)

class Enrollment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_name = db.Column(db.String(120), nullable=False)
    student_email = db.Column(db.String(120), nullable=False)
    student_phone = db.Column(db.String(64), nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=True)  # Прямая связь со студентом
    student = db.relationship('Student', backref='enrollments')  # Связь со студентом
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    course = db.relationship('Course', backref='enrollments')
    teacher_id = db.Column(db.Integer, db.ForeignKey('teacher.id'))
    teacher = db.relationship('Teacher', backref='enrollments')
    group_id = db.Column(db.Integer, db.ForeignKey('group.id'))
    group = db.relationship('Group', backref='enrollments')
    abonement_type_id = db.Column(db.Integer, db.ForeignKey('abonement_type.id'))
    abonement_type = db.relationship('AbonementType', backref='enrollments')
    payment_amount = db.Column(db.Float, nullable=False)
    card_number = db.Column(db.String(64))
    card_holder = db.Column(db.String(120))
    status = db.Column(db.String(32), default='pending')  # pending, approved, rejected
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_deleted = db.Column(db.Boolean, default=False)  # Флаг для корзины

class Report(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text)

# Обёртка для входа оқытушы и кураторов (Flask-Login)
class AuthIdentity(UserMixin):
    def __init__(self, obj, kind):
        self._obj = obj
        self._kind = kind  # 'user' | 'teacher' | 'curator'
    @property
    def id(self): return self._obj.id
    @property
    def role(self):
        if self._kind == 'user': return self._obj.role
        return self._kind
    @property
    def name(self):
        if self._kind == 'user': return self._obj.name
        return self._obj.full_name
    @property
    def email(self):
        if self._kind == 'user': return self._obj.email
        return self._obj.email or ''
    def get_id(self):
        return f"{self._kind}:{self._obj.id}"
    @property
    def is_active(self): return True
    def check_password(self, pw): return self._obj.check_password(pw)
    def set_password(self, pw): self._obj.set_password(pw)

@login_manager.user_loader
def load_user(user_id):
    if not user_id:
        return None
    # Поддерживаем два формата идентификатора:
    # 1) цифровой ID (legacy) — используется для обычного User (get_id -> '1')
    # 2) формат "kind:id" для обёртки AuthIdentity (например, 'teacher:3')
    if ':' not in user_id:
        try:
            mid = int(user_id)
        except ValueError:
            return None
        u = User.query.get(mid)
        return u if u else None

    kind, idx = user_id.split(':', 1)
    try:
        mid = int(idx)
    except ValueError:
        return None
    if kind == 'user':
        u = User.query.get(mid)
        return u if u else None
    if kind == 'teacher':
        t = Teacher.query.get(mid)
        return AuthIdentity(t, 'teacher') if t and not t.is_deleted else None
    if kind == 'curator':
        c = Curator.query.get(mid)
        return AuthIdentity(c, 'curator') if c and not c.is_deleted else None
    return None

def validate_password(password):
    """
    Валидация пароля:
    - Минимум 8 символов
    - Должны быть и цифры, и буквы
    - Не должен начинаться со специальных символов
    """
    if not password:
        return False, "Құпия сөз енгізіңіз"
    
    if len(password) < 8:
        return False, "Құпия сөз кемінде 8 таңбадан тұруы керек"
    
    has_letter = any(c.isalpha() for c in password)
    has_digit = any(c.isdigit() for c in password)
    
    if not has_letter:
        return False, "Құпия сөзде кемінде бір әріп болуы керек"
    
    if not has_digit:
        return False, "Құпия сөзде кемінде бір цифр болуы керек"
    
    # Проверяем, что пароль не начинается со специальных символов
    import string
    special_chars = string.punctuation
    if password[0] in special_chars:
        return False, "Құпия сөз арнайы таңбалардан басталуы мүмкін емес"
    
    return True, ""

# ===== PAGES =====
@app.route("/")
def home():
    # Показываем только курсы, добавленные админом из базы данных (не удаленные)
    courses = Course.query.filter_by(is_deleted=False).order_by(Course.id.desc()).limit(8).all()
    # Показываем всех преподавателей для карусели
    teachers = Teacher.query.order_by(Teacher.id.desc()).all()
    return render_template("index.html", courses=courses, teachers=teachers)

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        email = request.form.get("email","").strip().lower()
        name = request.form.get("name","").strip()
        role = request.form.get("role","employee").strip().lower()
        password = request.form.get("password","")
        if not email or not name or not password:
            flash("Барлық өрістерді толтырыңыз", "danger"); return redirect(url_for("register"))
        # Проверка: регистрация только для сотрудников
        if role != "employee":
            flash("Тіркелу тек қызметкерлер үшін қолжетімді. Админ коскаынын кутыныз.", "warning")
            return redirect(url_for("register"))
        if User.query.filter_by(email=email).first():
            flash("Осы email-мен пайдаланушы қазірдің өзінде бар", "warning"); return redirect(url_for("register"))
        # Валидация пароля
        is_valid, error_msg = validate_password(password)
        if not is_valid:
            flash(error_msg, "danger")
            return redirect(url_for("register"))
        u = User()
        u.email = email
        u.name = name
        u.role = role
        u.set_password(password)
        db.session.add(u); db.session.commit()
        # Автоматически логиним пользователя после регистрации
        login_user(u)
        flash("Тіркелу сәтті! Сіз жүйеге кірдіңіз.", "success")
        if u.role in ("employee","admin"):
            return redirect(url_for("dashboard"))
        return redirect(url_for("home"))
    return render_template("register.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email","").strip().lower()
        pw = request.form.get("password","")
        # 1) Админ/Қызметкер — User
        user = User.query.filter_by(email=email).first()
        if user and user.check_password(pw):
            login_user(user)
            if user.role in ("employee","admin"):
                return redirect(url_for("dashboard"))
            return redirect(url_for("home"))
        # 2) Оқытушы — Teacher
        teacher = Teacher.query.filter(db.func.lower(Teacher.email) == email, Teacher.is_deleted == False).first()
        if teacher and teacher.check_password(pw):
            login_user(AuthIdentity(teacher, 'teacher'), remember=True)
            return redirect(url_for("dashboard"))
        # 3) Куратор — Curator
        curator = Curator.query.filter(db.func.lower(Curator.email) == email, Curator.is_deleted == False).first()
        if curator and curator.check_password(pw):
            login_user(AuthIdentity(curator, 'curator'), remember=True)
            return redirect(url_for("dashboard"))
        flash("Қате email немесе құпия сөз", "danger")
        return redirect(url_for("login"))
    return render_template("login.html")

@app.route("/logout")
@login_required
def logout():
    logout_user(); flash("Сіз аккаунттан шықтыңыз", "info")
    return redirect(url_for("home"))

# ===== DASHBOARD + CRUD =====
def _ensure_employee():
    if not current_user.is_authenticated:
        flash("Тек қызметкерлерге қолжетімді", "warning")
        return False
    if current_user.role not in ("employee","admin","teacher","curator"):
        flash("Тек қызметкерлерге қолжетімді", "warning")
        return False
    return True

@app.route("/purchase")
def purchase():

    courses = Course.query.filter_by(is_deleted=False).all()
    return render_template("purchase.html", courses=courses)

@app.route("/purchase/submit", methods=["POST"])
def purchase_submit():
    data = {
        "student_name": request.form.get("student_name", "").strip(),
        "student_email": request.form.get("student_email", "").strip(),
        "student_phone": request.form.get("student_phone", "").strip(),
        "course_id": request.form.get("course_id"),
        "teacher_id": request.form.get("teacher_id"),
        "group_id": request.form.get("group_id"),
        "card_number": request.form.get("card_number", "").strip(),
        "card_holder": request.form.get("card_holder", "").strip(),
    }
    
    if not all([data["student_name"], data["student_email"], data["student_phone"], data["course_id"], data["teacher_id"], data["group_id"]]):
        flash("Барлық міндетті өрістерді толтырыңыз (топ таңдау міндетті)", "danger")
        return redirect(url_for("purchase"))
    
    try:
        course = Course.query.get(int(data["course_id"]))
        
        if not course:
            flash("Курс табылмады", "danger")
            return redirect(url_for("purchase"))
        
        enrollment = Enrollment()
        enrollment.student_name = data["student_name"]
        enrollment.student_email = data["student_email"]
        enrollment.student_phone = data["student_phone"]
        enrollment.course_id = int(data["course_id"])
        enrollment.teacher_id = int(data["teacher_id"])
        enrollment.group_id = int(data["group_id"])
        # Получаем цену курса
        course = Course.query.get(int(data["course_id"]))
        enrollment.payment_amount = course.price if course else 0
        enrollment.card_number = data["card_number"][-4:] if data["card_number"] and len(data["card_number"]) >= 4 else None
        enrollment.card_holder = data["card_holder"]
        enrollment.status = "pending"
        
        # Проверяем доступность места в группе (с учетом реальных учеников и резервов)
        if enrollment.group_id:
            group = Group.query.get(enrollment.group_id)
            if group:
                # Считаем реальных учеников (одобренные запросы)
                real_students = Enrollment.query.filter_by(group_id=group.id, status='approved', is_deleted=False).count()
                # Считаем резервы (pending запросы)
                reserved_places = Enrollment.query.filter_by(group_id=group.id, status='pending', is_deleted=False).count()
                # Проверяем, есть ли свободные места
                if real_students + reserved_places >= group.max_students:
                    flash(f"Қате: '{group.name}' тобы толық. Басқа топты таңдаңыз.", "danger")
                    return redirect(url_for("purchase"))
                # Место резервируется автоматически через статус 'pending' - не нужно менять current_students
        
        db.session.add(enrollment)
        db.session.commit()
        
        return redirect(url_for("enrollment_status", enrollment_id=enrollment.id))
    except ValueError:
        flash("Қате деректер", "danger")
        return redirect(url_for("purchase"))
    except Exception as e:
        flash(f"Өтініш құру кезінде қате: {str(e)}", "danger")
        return redirect(url_for("purchase"))

@app.route("/enrollment/<int:enrollment_id>")
def enrollment_status(enrollment_id):
    enrollment = Enrollment.query.get_or_404(enrollment_id)
    return render_template("enrollment_status.html", enrollment=enrollment)

@app.route("/dashboard")
@login_required
def dashboard():
    if not _ensure_employee(): return redirect(url_for("home"))
    enrollments_list = Enrollment.query.filter_by(is_deleted=False).options(
        joinedload(Enrollment.course),
        joinedload(Enrollment.teacher),
        joinedload(Enrollment.student),
        joinedload(Enrollment.group).joinedload(Group.teacher)
    ).order_by(
        case((Enrollment.status == 'pending', 1), else_=2),
        Enrollment.id.desc()
    ).all()
    
    # Отладочная информация
    approved_enrollments = [e for e in enrollments_list if e.status == 'approved']
    print(f"DEBUG: Total enrollments: {len(enrollments_list)}, Approved: {len(approved_enrollments)}")
    for e in approved_enrollments[:5]:  # Первые 5 для отладки
        print(f"DEBUG: Approved enrollment - name: {e.student_name}, phone: {e.student_phone}, course: {e.course.title if e.course else 'None'}, teacher: {e.teacher.full_name if e.teacher else 'None'}, group: {e.group.name if e.group else 'None'}")
    
    data = {
        "students": Student.query.filter_by(is_deleted=False).order_by(Student.id.desc()).all(),
        "deleted_students": Student.query.filter_by(is_deleted=True).order_by(Student.id.desc()).all(),
        "teachers": Teacher.query.filter_by(is_deleted=False).order_by(Teacher.id.desc()).all(),
        "deleted_teachers": Teacher.query.filter_by(is_deleted=True).order_by(Teacher.id.desc()).all(),
        "curators": Curator.query.filter_by(is_deleted=False).order_by(Curator.id.desc()).all(),
        "deleted_curators": Curator.query.filter_by(is_deleted=True).order_by(Curator.id.desc()).all(),
        "courses": Course.query.filter_by(is_deleted=False).order_by(Course.id.desc()).all(),
        "deleted_courses": Course.query.filter_by(is_deleted=True).order_by(Course.id.desc()).all(),
        "reports": Report.query.order_by(Report.id.desc()).all(),
        "groups": Group.query.filter_by(is_deleted=False).order_by(Group.id.desc()).all(),
        "deleted_groups": Group.query.filter_by(is_deleted=True).order_by(Group.id.desc()).all(),
        "enrollments": enrollments_list,
        "deleted_enrollments": Enrollment.query.filter_by(is_deleted=True).order_by(Enrollment.id.desc()).all(),
    }
    return render_template("dashboard.html", **data)

@app.post("/add/student")
@login_required
def add_student():
    if not _ensure_employee(): return redirect(url_for("home"))
    s = Student()
    s.full_name = request.form.get("full_name","").strip()
    s.phone = request.form.get("phone","").strip()
    s.city = request.form.get("city","").strip()
    s.notes = request.form.get("notes","").strip()
    if s.full_name: db.session.add(s); db.session.commit(); flash("Оқушы қосылды","success")
    return redirect(url_for("dashboard"))

@app.post("/add/teacher")
@login_required
def add_teacher():
    if not _ensure_employee(): return redirect(url_for("home"))
    t = Teacher()
    t.full_name = request.form.get("full_name","").strip()
    phone_value = request.form.get("phone","").strip()
    # Удаляем все нецифровые символы и оставляем только 11 цифр
    phone_value = ''.join(filter(str.isdigit, phone_value))[:11]
    t.phone = phone_value
    t.email = request.form.get("email","").strip()
    t.photo_url = request.form.get("photo_url","").strip()
    t.workplace = request.form.get("workplace","").strip()
    t.education = request.form.get("education","").strip()
    experience_value = request.form.get("experience_display","").strip() or request.form.get("experience","").strip()
    if experience_value and not experience_value.endswith("жыл"):
        experience_value = experience_value + " жыл"
    t.experience = experience_value
    if t.full_name:
        db.session.add(t)
        db.session.flush()  # Получаем ID преподавателя
        
        # Добавляем выбранные курсы
        course_ids = request.form.getlist("course_ids")
        for course_id in course_ids:
            try:
                course = Course.query.get(int(course_id))
                if course:
                    t.courses.append(course)
            except (ValueError, TypeError):
                continue
        
        db.session.commit()
        flash("Оқытушы қосылды","success")
    return redirect(url_for("dashboard") + "#teachers")

@app.post("/add/curator")
@login_required
def add_curator():
    if not _ensure_employee(): return redirect(url_for("home"))
    c = Curator()
    c.full_name = request.form.get("full_name","").strip()
    phone_value = request.form.get("phone","").strip()
    # Удаляем все нецифровые символы и оставляем только 11 цифр
    phone_value = ''.join(filter(str.isdigit, phone_value))[:11]
    c.phone = phone_value
    c.city = request.form.get("city","").strip()
    c.email = request.form.get("email","").strip()
    if c.full_name: 
        db.session.add(c)
        db.session.commit()
        flash("Куратор қосылды","success")
    return redirect(url_for("dashboard") + "#curators")

@app.post("/add/abonement")
@login_required
def add_abonement():
    if not _ensure_employee(): return redirect(url_for("home"))
    lessons_total = int(request.form.get("lessons_total","48") or 48)
    a = Abonement()
    a.student_name = request.form.get("student_name", "").strip()
    a.course_name = request.form.get("course_name", "").strip()
    a.lessons_total = lessons_total
    a.lessons_left = int(request.form.get("lessons_left", str(lessons_total)) or lessons_total)
    a.status = request.form.get("status","active")
    if a.student_name and a.course_name: db.session.add(a); db.session.commit(); flash("Абонемент қосылды","success")
    return redirect(url_for("dashboard"))

@app.post("/add/course")
@login_required
def add_course():
    if not _ensure_employee(): return redirect(url_for("home"))
    c = Course()
    c.title = request.form.get("title", "").strip()
    c.description = request.form.get("description", "").strip()
    c.level = request.form.get("level", "").strip()
    c.language = request.form.get("language", "").strip()
    c.modality = request.form.get("modality", "").strip()
    c.price = float(request.form.get("price", 0) or 0)
    c.duration_weeks = int(request.form.get("duration_weeks", 12) or 12)
    c.duration_months = int(request.form.get("duration_months", 1) or 1)
    c.age_from = int(request.form.get("age_from", 10) or 10)
    c.teacher_id = int(request.form.get("teacher_id", 0) or 0) if request.form.get("teacher_id") else None
    c.image_url = request.form.get("image_url", "").strip()
    if c.title:
        db.session.add(c)
        db.session.flush()  # Получаем ID курса
        
        # Добавляем выбранных педагогов через many-to-many
        teacher_ids = request.form.getlist("teacher_ids")
        for teacher_id in teacher_ids:
            try:
                teacher = Teacher.query.get(int(teacher_id))
                if teacher:
                    teacher.courses.append(c)
            except (ValueError, TypeError):
                continue
        
        # Также добавляем педагога из teacher_id, если он указан и еще не добавлен
        if c.teacher_id:
            direct_teacher = Teacher.query.get(c.teacher_id)
            if direct_teacher and c not in direct_teacher.courses:
                direct_teacher.courses.append(c)
        
        db.session.commit()
        flash("Курс қосылды","success")
    return redirect(url_for("dashboard") + "#courses")

@app.post("/add/report")
@login_required
def add_report():
    if not _ensure_employee(): return redirect(url_for("home"))
    r = Report()
    r.title = request.form.get("title", "").strip()
    r.content = request.form.get("content", "").strip()
    if r.title: db.session.add(r); db.session.commit(); flash("Отчет добавлен","success")
    return redirect(url_for("dashboard"))

@app.route("/api/teachers/<int:course_id>")
def api_teachers_by_course(course_id):
    """Получить оқытушы для курса"""
    course = Course.query.filter_by(id=course_id, is_deleted=False).first_or_404()
    # Получаем оқытушы через связь many-to-many
    teachers = course.teachers.filter(Course.is_deleted == False).all()
    # Также добавляем оқытушы, которые назначены на курс напрямую (для обратной совместимости)
    if course.teacher_id:
        direct_teacher = Teacher.query.get(course.teacher_id)
        if direct_teacher and direct_teacher not in teachers:
            teachers.append(direct_teacher)
    return jsonify([{"id": t.id, "name": t.full_name} for t in teachers])

@app.route("/api/groups/<int:teacher_id>")
def api_groups_by_teacher(teacher_id):
    """Получить свободные топы для оқытушы"""
    import json
    # Получаем все группы учителя (не удаленные)
    all_groups = Group.query.filter_by(teacher_id=teacher_id, is_deleted=False).all()
    groups = []
    for group in all_groups:
        # Считаем реальных учеников и резервы (только не удаленные)
        real_students = Enrollment.query.filter_by(group_id=group.id, status='approved', is_deleted=False).count()
        reserved_places = Enrollment.query.filter_by(group_id=group.id, status='pending', is_deleted=False).count()
        # Показываем только группы с доступными местами
        if real_students + reserved_places < group.max_students:
            groups.append(group)
    result = []
    days_map = {
        'monday': 'Дүйсенбі',
        'tuesday': 'Сейсенбі',
        'wednesday': 'Сәрсенбі',
        'thursday': 'Бейсенбі',
        'friday': 'Жұма',
        'saturday': 'Сенбі',
        'sunday': 'Жексенбі'
    }
    for g in groups:
        schedule_text = ""
        if g.selected_days:
            try:
                schedule_data = json.loads(g.selected_days)
                schedule_parts = []
                for item in schedule_data:
                    day_label = days_map.get(item.get('day', ''), item.get('day', ''))
                    time = item.get('time', '')
                    if day_label and time:
                        schedule_parts.append(f"{day_label}, {time}")
                schedule_text = "; ".join(schedule_parts) if schedule_parts else ""
            except:
                schedule_text = g.schedule or ""
        else:
            schedule_text = g.schedule or ""
        result.append({"id": g.id, "schedule": schedule_text})
    return jsonify(result)

@app.post("/add/group")
@login_required
def add_group():
    if not _ensure_employee(): return redirect(url_for("home"))
    import json
    
    g = Group()
    g.name = request.form.get("name", "").strip()
    g.course_id = int(request.form.get("course_id", 0) or 0)
    g.teacher_id = int(request.form.get("teacher_id", 0) or 0) if request.form.get("teacher_id") else None
    g.schedule = request.form.get("schedule", "").strip()
    g.max_students = int(request.form.get("max_students", 12) or 12)
    g.lessons_per_week = int(request.form.get("lessons_per_week", 1) or 1)
    
    # Сохраняем выбранные дни недели и время как JSON строку
    selected_days_list = request.form.getlist("selected_days")
    lesson_times_list = request.form.getlist("lesson_times")
    # Создаем список объектов {day: ..., time: ...}
    schedule_data = []
    for i, day in enumerate(selected_days_list):
        if day:
            schedule_data.append({
                'day': day,
                'time': lesson_times_list[i] if i < len(lesson_times_list) else ''
            })
    g.selected_days = json.dumps(schedule_data) if schedule_data else None
    
    # Проверка конфликта расписания педагога
    if g.teacher_id and schedule_data:
        existing_groups = Group.query.filter_by(teacher_id=g.teacher_id).filter(Group.id != g.id).all()
        for existing_group in existing_groups:
            if existing_group.selected_days:
                try:
                    existing_schedule = json.loads(existing_group.selected_days)
                    # Проверяем пересечение дней и времени
                    for new_item in schedule_data:
                        for existing_item in existing_schedule:
                            if new_item.get('day') == existing_item.get('day') and new_item.get('time') == existing_item.get('time'):
                                teacher = Teacher.query.get(g.teacher_id)
                                teacher_name = teacher.full_name if teacher else "Оқытушы"
                                day_label = {'monday': 'Дүйсенбі', 'tuesday': 'Сейсенбі', 'wednesday': 'Сәрсенбі', 
                                           'thursday': 'Бейсенбі', 'friday': 'Жұма', 'saturday': 'Сенбі', 'sunday': 'Жексенбі'}.get(new_item.get('day'), new_item.get('day'))
                                flash(f"Қате: {teacher_name} оқытушы {day_label} күні {new_item.get('time')} уақытында бос емес. Басқа уақытты таңдаңыз.", "danger")
                                return redirect(url_for("dashboard") + "#groups")
                except:
                    pass
    
    if g.name and g.course_id:
        db.session.add(g)
        db.session.commit()
        flash("Топ қосылды", "success")
    return redirect(url_for("dashboard") + "#groups")

@app.post("/add/abonement_type")
@login_required
def add_abonement_type():
    if not _ensure_employee(): return redirect(url_for("home"))
    a = AbonementType()
    a.name = request.form.get("name", "").strip()
    a.lessons_count = int(request.form.get("lessons_count", 48) or 48)
    a.price = float(request.form.get("price", 0) or 0)
    a.duration_months = int(request.form.get("duration_months", 1) or 1)
    if a.name: db.session.add(a); db.session.commit(); flash("Абонемент түрі қосылды","success")
    return redirect(url_for("dashboard"))

@app.post("/enrollment/<int:enrollment_id>/approve")
@login_required
def approve_enrollment(enrollment_id):
    if not _ensure_employee(): return redirect(url_for("home"))
    enrollment = Enrollment.query.get_or_404(enrollment_id)
    
    # При одобрении запроса увеличиваем количество реальных учеников
    if enrollment.group_id:
        group = Group.query.get(enrollment.group_id)
        if group:
            # Считаем реальных учеников (одобренные запросы, исключая текущий)
            real_students = Enrollment.query.filter(
                Enrollment.group_id == group.id,
                Enrollment.status == 'approved',
                Enrollment.is_deleted == False,
                Enrollment.id != enrollment_id
            ).count()
            # Проверяем, не превысит ли одобрение максимальное количество
            if real_students + 1 > group.max_students:
                flash(f"Қате: '{group.name}' тобы толық. Максималды оқушылар саны: {group.max_students}.", "danger")
                return redirect(url_for("dashboard") + "#enrollments")
            # Обновляем current_students на основе реальных одобренных запросов (включая текущий)
            group.current_students = real_students + 1
    
    enrollment.status = "approved"
    
    # Автоматически создаем запись в таблице Student при одобрении
    # Нормализуем телефон для поиска (убираем пробелы и спецсимволы)
    def normalize_phone(phone):
        if not phone:
            return ""
        return ''.join(filter(str.isdigit, phone))
    
    normalized_enrollment_phone = normalize_phone(enrollment.student_phone)
    
    # Ищем существующего студента по имени и нормализованному телефону
    existing_student = None
    for student in Student.query.filter_by(is_deleted=False).all():
        if (student.full_name.strip().lower() == enrollment.student_name.strip().lower() and 
            normalize_phone(student.phone) == normalized_enrollment_phone):
            existing_student = student
            break
    
    if not existing_student:
        student = Student()
        student.full_name = enrollment.student_name.strip()
        student.phone = enrollment.student_phone.strip()
        # Добавляем город из enrollment, если есть
        student.city = enrollment.student_email.split('@')[0] if enrollment.student_email else None
        db.session.add(student)
        db.session.flush()  # Получаем ID студента
    else:
        student = existing_student
    
    # Связываем enrollment со студентом
    enrollment.student_id = student.id
    
    db.session.commit()
    flash("Өтініш мақұлданды және оқушы тізімге қосылды", "success")
    return redirect(url_for("dashboard") + "#enrollments")

@app.post("/enrollment/<int:enrollment_id>/reject")
@login_required
def reject_enrollment(enrollment_id):
    if not _ensure_employee(): return redirect(url_for("home"))
    enrollment = Enrollment.query.get_or_404(enrollment_id)
    
    # При отклонении запроса место освобождается автоматически (статус меняется на rejected)
    # current_students не меняется, так как это был только резерв (pending), а не реальный ученик
    # Обновляем current_students на основе реальных одобренных запросов
    if enrollment.group_id:
        group = Group.query.get(enrollment.group_id)
        if group:
            real_students = Enrollment.query.filter_by(group_id=group.id, status='approved', is_deleted=False).count()
            group.current_students = real_students
    
    enrollment.status = "rejected"
    db.session.commit()
    flash("Өтініш қабылданбады және топтағы орын босатылды", "info")
    return redirect(url_for("dashboard") + "#enrollments")

@app.post("/edit/<entity>/<int:item_id>")
@login_required
def edit_entity(entity, item_id):
    if not _ensure_employee(): return redirect(url_for("home"))
    model_map = {
        'student': Student, 'teacher': Teacher, 'curator': Curator,
        'abonement': Abonement, 'course': Course, 'report': Report,
        'group': Group, 'abonement_type': AbonementType
    }
    Model = model_map.get(entity)
    if not Model:
        flash("Қате нысан түрі", "danger")
        return redirect(url_for("dashboard"))
    
    obj = Model.query.get_or_404(item_id)
    
    if entity == 'student':
        obj.full_name = request.form.get("full_name", "").strip()
        obj.phone = request.form.get("phone", "").strip()
        obj.city = request.form.get("city", "").strip()
        obj.notes = request.form.get("notes", "").strip()
    elif entity == 'teacher':
        obj.full_name = request.form.get("full_name", "").strip()
        phone_value = request.form.get("phone", "").strip()
        # Удаляем все нецифровые символы и оставляем только 11 цифр
        phone_value = ''.join(filter(str.isdigit, phone_value))[:11]
        obj.phone = phone_value
        obj.email = request.form.get("email", "").strip()
        obj.photo_url = request.form.get("photo_url", "").strip()
        obj.workplace = request.form.get("workplace", "").strip()
        obj.education = request.form.get("education", "").strip()
        experience_value = request.form.get("experience_display","").strip() or request.form.get("experience", "").strip()
        if experience_value and not experience_value.endswith("жыл"):
            experience_value = experience_value + " жыл"
        obj.experience = experience_value
        # Обновляем курсы
        course_ids = request.form.getlist("course_ids")
        # Удаляем старые связи
        for course in list(obj.courses):
            obj.courses.remove(course)
        # Добавляем новые связи
        for course_id in course_ids:
            try:
                course = Course.query.get(int(course_id))
                if course:
                    obj.courses.append(course)
            except (ValueError, TypeError):
                continue
    elif entity == 'curator':
        obj.full_name = request.form.get("full_name", "").strip()
        phone_value = request.form.get("phone", "").strip()
        # Удаляем все нецифровые символы и оставляем только 11 цифр
        phone_value = ''.join(filter(str.isdigit, phone_value))[:11]
        obj.phone = phone_value
        obj.city = request.form.get("city", "").strip()
        obj.email = request.form.get("email", "").strip()
    elif entity == 'abonement':
        obj.student_name = request.form.get("student_name", "").strip()
        obj.course_name = request.form.get("course_name", "").strip()
        obj.lessons_total = int(request.form.get("lessons_total", 48) or 48)
        obj.lessons_left = int(request.form.get("lessons_left", 48) or 48)
        obj.status = request.form.get("status", "active")
    elif entity == 'course':
        obj.title = request.form.get("title", "").strip()
        obj.description = request.form.get("description", "").strip()
        obj.level = request.form.get("level", "").strip()
        obj.language = request.form.get("language", "").strip()
        obj.modality = request.form.get("modality", "").strip()
        obj.price = float(request.form.get("price", 0) or 0)
        obj.duration_weeks = int(request.form.get("duration_weeks", 12) or 12)
        obj.duration_months = int(request.form.get("duration_months", 1) or 1)
        obj.age_from = int(request.form.get("age_from", 10) or 10)
        obj.teacher_id = int(request.form.get("teacher_id", 0) or 0) if request.form.get("teacher_id") else None
        obj.image_url = request.form.get("image_url", "").strip()
        # Обновляем педагогов для курса
        teacher_ids = request.form.getlist("teacher_ids")
        # Удаляем старые связи
        for teacher in obj.teachers.all():
            teacher.courses.remove(obj)
        # Добавляем новые связи
        for teacher_id in teacher_ids:
            try:
                teacher = Teacher.query.get(int(teacher_id))
                if teacher:
                    teacher.courses.append(obj)
            except (ValueError, TypeError):
                continue
        # Также добавляем педагога из teacher_id, если он указан и еще не добавлен
        if obj.teacher_id:
            direct_teacher = Teacher.query.get(obj.teacher_id)
            if direct_teacher and obj not in direct_teacher.courses:
                direct_teacher.courses.append(obj)
    elif entity == 'group':
        import json
        obj.name = request.form.get("name", "").strip()
        obj.course_id = int(request.form.get("course_id", 0) or 0)
        obj.teacher_id = int(request.form.get("teacher_id", 0) or 0) if request.form.get("teacher_id") else None
        obj.schedule = request.form.get("schedule", "").strip()
        obj.lessons_per_week = int(request.form.get("lessons_per_week", 1) or 1)
        # Сохраняем выбранные дни недели и время как JSON строку
        selected_days_list = request.form.getlist("selected_days")
        lesson_times_list = request.form.getlist("lesson_times")
        # Создаем список объектов {day: ..., time: ...}
        schedule_data = []
        for i, day in enumerate(selected_days_list):
            if day:
                schedule_data.append({
                    'day': day,
                    'time': lesson_times_list[i] if i < len(lesson_times_list) else ''
                })
        
        # Проверка конфликта расписания педагога
        if obj.teacher_id and schedule_data:
            existing_groups = Group.query.filter_by(teacher_id=obj.teacher_id).filter(Group.id != obj.id).all()
            for existing_group in existing_groups:
                if existing_group.selected_days:
                    try:
                        existing_schedule = json.loads(existing_group.selected_days)
                        # Проверяем пересечение дней и времени
                        for new_item in schedule_data:
                            for existing_item in existing_schedule:
                                if new_item.get('day') == existing_item.get('day') and new_item.get('time') == existing_item.get('time'):
                                    teacher = Teacher.query.get(obj.teacher_id)
                                    teacher_name = teacher.full_name if teacher else "Оқытушы"
                                    day_label = {'monday': 'Дүйсенбі', 'tuesday': 'Сейсенбі', 'wednesday': 'Сәрсенбі', 
                                               'thursday': 'Бейсенбі', 'friday': 'Жұма', 'saturday': 'Сенбі', 'sunday': 'Жексенбі'}.get(new_item.get('day'), new_item.get('day'))
                                    flash(f"Қате: {teacher_name} оқытушы {day_label} күні {new_item.get('time')} уақытында бос емес. Басқа уақытты таңдаңыз.", "danger")
                                    return redirect(url_for("dashboard") + "#groups")
                    except:
                        pass
        
        obj.selected_days = json.dumps(schedule_data) if schedule_data else None
        obj.max_students = int(request.form.get("max_students", 12) or 12)
    elif entity == 'abonement_type':
        obj.name = request.form.get("name", "").strip()
        obj.lessons_count = int(request.form.get("lessons_count", 48) or 48)
        obj.price = float(request.form.get("price", 0) or 0)
        obj.duration_months = int(request.form.get("duration_months", 1) or 1)
    elif entity == 'report':
        obj.title = request.form.get("title", "").strip()
        obj.content = request.form.get("content", "").strip()
    
    db.session.commit()
    flash("Өзгерістер сақталды", "success")
    # Определяем, на какую вкладку вернуться
    tab_hash = ""
    if entity == 'teacher':
        tab_hash = "#teachers"
    elif entity == 'course':
        tab_hash = "#courses"
    elif entity == 'student':
        tab_hash = "#students"
    elif entity == 'group':
        tab_hash = "#groups"
    return redirect(url_for("dashboard") + tab_hash)

@app.post("/delete/<entity>/<int:item_id>")
@login_required
def delete_entity(entity, item_id):
    if not _ensure_employee(): return redirect(url_for("home"))
    model_map = {
        'student':Student,'teacher':Teacher,'curator':Curator,'abonement':Abonement,
        'course':Course,'report':Report,'group':Group,'abonement_type':AbonementType,
        'enrollment':Enrollment
    }
    Model = model_map.get(entity)
    if Model:
        obj = Model.query.get(item_id)
        if obj:
            # Для всех сущностей используем soft delete (помечаем как удаленные)
            # Если удаляем enrollment, нужно уменьшить current_students в группе, если запрос был одобрен
            if entity == 'enrollment':
                if obj.group_id:
                    group = Group.query.get(obj.group_id)
                    if group:
                        # Считаем реальных учеников (одобренные запросы, исключая удаляемый)
                        real_students = Enrollment.query.filter_by(group_id=group.id, status='approved', is_deleted=False).count()
                        if obj.status == 'approved':
                            # Если удаляемый запрос был одобрен, уменьшаем счетчик
                            group.current_students = max(0, real_students - 1)
                        else:
                            # Если был pending, просто обновляем на актуальное значение
                            group.current_students = real_students
            
            # Если удаляем студента, нужно обновить все связанные группы
            if entity == 'student':
                # Находим все одобренные enrollments этого студента
                student_enrollments = Enrollment.query.filter_by(
                    student_id=obj.id, 
                    status='approved', 
                    is_deleted=False
                ).all()
                
                # Обновляем счетчики в группах
                for enrollment in student_enrollments:
                    if enrollment.group_id:
                        group = Group.query.get(enrollment.group_id)
                        if group:
                            # Пересчитываем реальных учеников в группе
                            real_students = Enrollment.query.filter_by(
                                group_id=group.id, 
                                status='approved', 
                                is_deleted=False
                            ).count()
                            group.current_students = real_students
            
            obj.is_deleted = True
            db.session.commit()
            
            # Сообщения для разных сущностей
            messages = {
                'course': "Курс себетке жіберілді",
                'teacher': "Оқытушы себетке жіберілді",
                'student': "Оқушы себетке жіберілді",
                'curator': "Куратор себетке жіберілді",
                'group': "Топ себетке жіберілді",
                'enrollment': "Өтініш себетке жіберілді"
            }
            flash(messages.get(entity, "Себетке жіберілді"), "info")
            
            # Редиректы на соответствующие панели
            redirect_map = {
                'course': '#courses',
                'teacher': '#teachers',
                'student': '#students',
                'curator': '#curators',
                'group': '#groups',
                'enrollment': '#enrollments'
            }
            return redirect(url_for("dashboard") + redirect_map.get(entity, ''))
    return redirect(url_for("dashboard"))

@app.post("/restore/<entity>/<int:item_id>")
@login_required
def restore_entity(entity, item_id):
    """Восстановить сущность из корзины"""
    if not _ensure_employee(): return redirect(url_for("home"))
    model_map = {
        'student': Student, 'teacher': Teacher, 'curator': Curator,
        'course': Course, 'group': Group, 'enrollment': Enrollment
    }
    Model = model_map.get(entity)
    if Model:
        obj = Model.query.get(item_id)
        if obj:
            obj.is_deleted = False
            
            # Если восстанавливаем студента, обновляем счетчики в группах
            if entity == 'student':
                # Находим все одобренные enrollments этого студента
                student_enrollments = Enrollment.query.filter_by(
                    student_id=obj.id, 
                    status='approved', 
                    is_deleted=False
                ).all()
                
                # Обновляем счетчики в группах
                for enrollment in student_enrollments:
                    if enrollment.group_id:
                        group = Group.query.get(enrollment.group_id)
                        if group:
                            # Пересчитываем реальных учеников в группе
                            real_students = Enrollment.query.filter_by(
                                group_id=group.id, 
                                status='approved', 
                                is_deleted=False
                            ).count()
                            group.current_students = real_students
            
            # Если восстанавливаем enrollment, обновляем счетчик группы
            if entity == 'enrollment':
                if obj.group_id and obj.status == 'approved':
                    group = Group.query.get(obj.group_id)
                    if group:
                        # Пересчитываем реальных учеников в группе
                        real_students = Enrollment.query.filter_by(
                            group_id=group.id, 
                            status='approved', 
                            is_deleted=False
                        ).count()
                        group.current_students = real_students
            
            db.session.commit()
            messages = {
                'course': "Курс қалпына келтірілді",
                'teacher': "Оқытушы қалпына келтірілді",
                'student': "Оқушы қалпына келтірілді",
                'curator': "Куратор қалпына келтірілді",
                'group': "Топ қалпына келтірілді",
                'enrollment': "Өтініш қалпына келтірілді"
            }
            flash(messages.get(entity, "Қалпына келтірілді"), "success")
            redirect_map = {
                'course': '#courses',
                'teacher': '#teachers',
                'student': '#students',
                'curator': '#curators',
                'group': '#groups',
                'enrollment': '#enrollments'
            }
            return redirect(url_for("dashboard") + redirect_map.get(entity, ''))
    return redirect(url_for("dashboard"))

@app.post("/permanent-delete/<entity>/<int:item_id>")
@login_required
def permanent_delete_entity(entity, item_id):
    """Окончательно удалить сущность из корзины"""
    if not _ensure_employee(): return redirect(url_for("home"))
    model_map = {
        'student': Student, 'teacher': Teacher, 'curator': Curator,
        'course': Course, 'group': Group, 'enrollment': Enrollment
    }
    Model = model_map.get(entity)
    if Model:
        obj = Model.query.get(item_id)
        if obj:
            # Удаляем связанные записи для курса
            if entity == 'course':
                Enrollment.query.filter_by(course_id=item_id).delete()
                Group.query.filter_by(course_id=item_id).delete()
            # Удаляем связанные записи для оқытушы
            elif entity == 'teacher':
                Enrollment.query.filter_by(teacher_id=item_id).delete()
                Group.query.filter_by(teacher_id=item_id).delete()
            # Удаляем связанные записи для группы
            elif entity == 'group':
                Enrollment.query.filter_by(group_id=item_id).delete()
            
            db.session.delete(obj)
            db.session.commit()
            
            messages = {
                'course': "Курс толығымен жойылды",
                'teacher': "Оқытушы толығымен жойылды",
                'student': "Оқушы толығымен жойылды",
                'curator': "Куратор толығымен жойылды",
                'group': "Топ толығымен жойылды",
                'enrollment': "Өтініш толығымен жойылды"
            }
            flash(messages.get(entity, "Толығымен жойылды"), "info")
            
            redirect_map = {
                'course': '#courses',
                'teacher': '#teachers',
                'student': '#students',
                'curator': '#curators',
                'group': '#groups',
                'enrollment': '#enrollments'
            }
            return redirect(url_for("dashboard") + redirect_map.get(entity, ''))
    return redirect(url_for("dashboard"))

@app.post("/profile/update")
@login_required
def update_profile():
    """Обновление данных профиля"""
    if not _ensure_employee(): return redirect(url_for("home"))
    
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    
    if not name or not email:
        flash("Барлық өрістерді толтырыңыз", "danger")
        return redirect(url_for("dashboard") + "#profile")
    
    obj = getattr(current_user, '_obj', current_user)
    kind = getattr(current_user, '_kind', 'user')
    
    if kind == 'user':
        existing = User.query.filter_by(email=email).first()
        if existing and existing.id != current_user.id:
            flash("Бұл email басқа пайдаланушыға тиесілі", "danger")
            return redirect(url_for("dashboard") + "#profile")
        obj.name = name
        obj.email = email
    elif kind == 'teacher':
        existing = Teacher.query.filter(db.func.lower(Teacher.email) == email.lower(), Teacher.id != obj.id).first()
        if existing:
            flash("Бұл email басқа оқытушыға тиесілі", "danger")
            return redirect(url_for("dashboard") + "#profile")
        obj.full_name = name
        obj.email = email
    else:
        existing = Curator.query.filter(db.func.lower(Curator.email) == email.lower(), Curator.id != obj.id).first()
        if existing:
            flash("Бұл email басқа кураторға тиесілі", "danger")
            return redirect(url_for("dashboard") + "#profile")
        obj.full_name = name
        obj.email = email
    
    db.session.commit()
    flash("Профиль деректері сәтті жаңартылды", "success")
    return redirect(url_for("dashboard"))

@app.post("/profile/change-password")
@login_required
def change_password():
    """Изменение пароля"""
    if not _ensure_employee(): return redirect(url_for("home"))
    
    current_password = request.form.get("current_password", "").strip()
    new_password = request.form.get("new_password", "").strip()
    confirm_password = request.form.get("confirm_password", "").strip()
    
    if not current_password or not new_password or not confirm_password:
        flash("Барлық өрістерді толтырыңыз", "danger")
        return redirect(url_for("dashboard") + "#profile")
    
    # Проверяем текущий пароль
    obj = getattr(current_user, '_obj', current_user)
    if not obj.check_password(current_password):
        flash("Қазіргі құпия сөз дұрыс емес", "danger")
        return redirect(url_for("dashboard") + "#profile")
    
    # Проверяем, что новый пароль и подтверждение совпадают
    if new_password != confirm_password:
        flash("Жаңа құпия сөздер сәйкес келмейді", "danger")
        return redirect(url_for("dashboard") + "#profile")
    
    # Валидация нового пароля
    is_valid, error_msg = validate_password(new_password)
    if not is_valid:
        flash(error_msg, "danger")
        return redirect(url_for("dashboard") + "#profile")
    
    # Устанавливаем новый пароль
    obj.set_password(new_password)
    db.session.commit()
    
    flash("Құпия сөз сәтті өзгертілді", "success")
    return redirect(url_for("dashboard"))

# init db on first run
with app.app_context():
    db.create_all()
    # Автоматически связываем старые курсы с преподавателями через teacher_id
    try:
        courses_with_teacher = Course.query.filter(Course.teacher_id.isnot(None), Course.is_deleted == False).all()
        for course in courses_with_teacher:
            if course.teacher_id:
                teacher = Teacher.query.get(course.teacher_id)
                if teacher and course not in teacher.courses:
                    teacher.courses.append(course)
        db.session.commit()
    except Exception as e:
        # Игнорируем ошибки при миграции
        pass
    
    # Миграция: добавляем student_id в существующие одобренные enrollments
    try:
        # Проверяем, есть ли колонка student_id (если нет, она будет создана при следующем create_all)
        from sqlalchemy import inspect
        inspector = inspect(db.engine)
        columns = [col['name'] for col in inspector.get_columns('enrollment')]
        
        if 'student_id' in columns:
            # Связываем существующие одобренные enrollments со студентами
            def normalize_phone(phone):
                if not phone:
                    return ""
                return ''.join(filter(str.isdigit, phone))
            
            approved_enrollments = Enrollment.query.filter_by(status='approved', is_deleted=False).filter(Enrollment.student_id.is_(None)).all()
            for enrollment in approved_enrollments:
                if not enrollment.student_id:
                    # Ищем студента по имени и телефону
                    normalized_enrollment_phone = normalize_phone(enrollment.student_phone)
                    for student in Student.query.filter_by(is_deleted=False).all():
                        if (student.full_name.strip().lower() == enrollment.student_name.strip().lower() and 
                            normalize_phone(student.phone) == normalized_enrollment_phone):
                            enrollment.student_id = student.id
                            break
            db.session.commit()
    except Exception as e:
        # Игнорируем ошибки при миграции
        print(f"Migration error (can be ignored): {e}")
        pass

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5001, debug=True)
