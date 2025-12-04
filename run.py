from app import create_app, db
from app.models import User, Role

app = create_app()

# 在应用上下文内创建数据库表
with app.app_context():
    db.create_all()
    
    # 创建默认角色
    admin_role = Role.query.filter_by(name='admin').first()
    user_role = Role.query.filter_by(name='user').first()
    
    if not admin_role:
        admin_role = Role(name='admin', description='系统管理员，具有所有功能权限')
        db.session.add(admin_role)
    
    if not user_role:
        user_role = Role(name='user', description='普通用户，只能查看数据报表和报告')
        db.session.add(user_role)
    
    db.session.commit()
    
    # 创建默认管理员用户
    if not User.query.filter_by(username='admin').first():
        admin = User(username='admin', email='admin@example.com')
        admin.set_password('admin123')
        admin.roles.append(admin_role)
        db.session.add(admin)
        db.session.commit()

if __name__ == '__main__':
    app.run(debug=True)
