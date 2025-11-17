"""
查看数据库模型信息的工具脚本
显示所有模型、表结构、字段信息等
"""

from app import create_app, db
from sqlalchemy import inspect
import os

def list_model_files():
    """查看 app/models 目录下的所有文件"""
    print("\n" + "=" * 70)
    print("方法1: 查看模型文件")
    print("=" * 70)
    
    models_path = os.path.join('app', 'models')
    
    if not os.path.exists(models_path):
        print(f"❌ 目录不存在: {models_path}")
        return
    
    print(f"\n📁 {models_path}/ 目录下的文件:\n")
    
    files = []
    for item in os.listdir(models_path):
        full_path = os.path.join(models_path, item)
        if os.path.isfile(full_path):
            size = os.path.getsize(full_path)
            files.append((item, size))
    
    files.sort()
    
    for filename, size in files:
        if filename.endswith('.py'):
            print(f"  📄 {filename:<30} ({size} bytes)")
        else:
            print(f"  📄 {filename:<30} ({size} bytes)")
    
    print(f"\n共找到 {len(files)} 个文件")

def list_database_tables():
    """查看数据库中的所有表"""
    print("\n" + "=" * 70)
    print("方法2: 查看数据库表")
    print("=" * 70)
    
    try:
        inspector = inspect(db.engine)
        tables = inspector.get_table_names()
        
        if not tables:
            print("\n❌ 数据库中没有表")
            print("提示: 可能需要运行 flask db upgrade 初始化数据库")
            return
        
        print(f"\n📊 数据库中的表 (共 {len(tables)} 个):\n")
        
        for i, table_name in enumerate(sorted(tables), 1):
            print(f"  {i:2d}. {table_name}")
        
    except Exception as e:
        print(f"\n❌ 查询失败: {e}")

def list_table_columns(table_name):
    """查看指定表的列信息"""
    try:
        inspector = inspect(db.engine)
        columns = inspector.get_columns(table_name)
        
        print(f"\n📋 表 '{table_name}' 的字段:")
        print("-" * 70)
        print(f"{'字段名':<20} {'类型':<20} {'可空':<10} {'默认值'}")
        print("-" * 70)
        
        for col in columns:
            col_name = col['name']
            col_type = str(col['type'])
            nullable = '是' if col['nullable'] else '否'
            default = col.get('default', 'None')
            print(f"{col_name:<20} {col_type:<20} {nullable:<10} {default}")
        
    except Exception as e:
        print(f"❌ 查询失败: {e}")

def list_all_models():
    """列出所有 SQLAlchemy 模型类"""
    print("\n" + "=" * 70)
    print("方法3: 查看已注册的SQLAlchemy模型")
    print("=" * 70)
    
    try:
        # 获取所有模型类
        models = db.Model.__subclasses__()
        
        if not models:
            print("\n❌ 没有找到模型类")
            print("提示: 确保已经导入了所有模型")
            return
        
        print(f"\n🔧 已注册的模型类 (共 {len(models)} 个):\n")
        
        for i, model in enumerate(sorted(models, key=lambda x: x.__name__), 1):
            table_name = model.__tablename__ if hasattr(model, '__tablename__') else '未知'
            module = model.__module__
            print(f"  {i:2d}. {model.__name__:<30} -> 表名: {table_name:<20} ({module})")
        
        return models
        
    except Exception as e:
        print(f"\n❌ 查询失败: {e}")
        return []

def show_model_details(model_class):
    """显示模型的详细信息"""
    print(f"\n" + "=" * 70)
    print(f"模型详情: {model_class.__name__}")
    print("=" * 70)
    
    try:
        # 获取表名
        table_name = model_class.__tablename__ if hasattr(model_class, '__tablename__') else '未知'
        print(f"表名: {table_name}")
        
        # 获取所有列
        print(f"\n字段列表:")
        print("-" * 70)
        
        columns = model_class.__table__.columns
        for col in columns:
            col_type = str(col.type)
            primary = "🔑 主键" if col.primary_key else ""
            nullable = "可空" if col.nullable else "不可空"
            unique = "唯一" if col.unique else ""
            
            attrs = [primary, nullable, unique]
            attrs_str = ", ".join([a for a in attrs if a])
            
            print(f"  • {col.name:<20} {col_type:<20} {attrs_str}")
        
        # 获取关系
        if hasattr(model_class, '__mapper__'):
            relationships = model_class.__mapper__.relationships
            if relationships:
                print(f"\n关系:")
                print("-" * 70)
                for rel in relationships:
                    print(f"  • {rel.key} -> {rel.mapper.class_.__name__}")
        
    except Exception as e:
        print(f"❌ 获取详情失败: {e}")

def interactive_mode():
    """交互式查看模式"""
    print("\n" + "=" * 70)
    print("方法4: 交互式查看表结构")
    print("=" * 70)
    
    try:
        inspector = inspect(db.engine)
        tables = inspector.get_table_names()
        
        if not tables:
            print("\n❌ 数据库中没有表")
            return
        
        print(f"\n请选择要查看的表:\n")
        for i, table in enumerate(sorted(tables), 1):
            print(f"  {i}. {table}")
        print(f"  0. 返回")
        
        choice = input("\n输入序号 (0-{}): ".format(len(tables))).strip()
        
        try:
            idx = int(choice)
            if idx == 0:
                return
            if 1 <= idx <= len(tables):
                table_name = sorted(tables)[idx - 1]
                list_table_columns(table_name)
                
                # 显示数据示例
                show_sample = input("\n是否显示数据示例? (y/n): ").strip().lower()
                if show_sample == 'y':
                    show_table_sample(table_name)
            else:
                print("❌ 无效的序号")
        except ValueError:
            print("❌ 请输入数字")
            
    except Exception as e:
        print(f"❌ 操作失败: {e}")

def show_table_sample(table_name):
    """显示表的数据示例"""
    try:
        result = db.engine.execute(f"SELECT * FROM {table_name} LIMIT 3")
        rows = result.fetchall()
        
        if not rows:
            print(f"\n表 '{table_name}' 中没有数据")
            return
        
        print(f"\n数据示例 (前3条):")
        print("-" * 70)
        
        # 获取列名
        columns = result.keys()
        
        # 打印表头
        header = " | ".join([f"{col:^15}" for col in columns])
        print(header)
        print("-" * 70)
        
        # 打印数据
        for row in rows:
            row_str = " | ".join([f"{str(val)[:15]:^15}" for val in row])
            print(row_str)
            
    except Exception as e:
        print(f"❌ 查询失败: {e}")

def check_specific_models():
    """检查特定的模型是否存在"""
    print("\n" + "=" * 70)
    print("方法5: 检查特定模型")
    print("=" * 70)
    
    # 常见的模型名称
    common_models = [
        'Station',
        'Train', 
        'User',
        'Passenger',
        'Order',
        'Ticket',
        'TrainStation',
    ]
    
    print("\n检查常见模型是否可导入:\n")
    
    for model_name in common_models:
        try:
            # 尝试导入
            if model_name == 'Station':
                from app.models import Station
                print(f"  ✅ {model_name:<20} 表名: {Station.__tablename__}")
            elif model_name == 'Train':
                from app.models.train_lib import Train
                print(f"  ✅ {model_name:<20} 表名: {Train.__tablename__}")
            elif model_name == 'User':
                from app.models.user_lib import User
                print(f"  ✅ {model_name:<20} 表名: {User.__tablename__}")
            elif model_name == 'Ticket':
                from app.models.ticket_lib import Ticket
                print(f"  ✅ {model_name:<20} 表名: {Ticket.__tablename__}")
            # 可以继续添加其他模型
        except ImportError as e:
            print(f"  ❌ {model_name:<20} 无法导入")
        except Exception as e:
            print(f"  ⚠️  {model_name:<20} 导入异常: {e}")

def main():
    """主函数"""
    print("\n" + "*" * 70)
    print("  数据库模型查看工具")
    print("*" * 70)
    
    app = create_app()
    
    with app.app_context():
        while True:
            print("\n请选择操作:")
            print("1. 查看 app/models 目录文件")
            print("2. 查看数据库中的所有表")
            print("3. 查看已注册的模型类")
            print("4. 交互式查看表结构和数据")
            print("5. 检查特定模型是否存在")
            print("6. 查看所有信息（全面检查）")
            print("0. 退出")
            
            choice = input("\n输入选项 (0-6): ").strip()
            
            if choice == '1':
                list_model_files()
            elif choice == '2':
                list_database_tables()
            elif choice == '3':
                models = list_all_models()
                if models:
                    show_detail = input("\n是否查看某个模型的详情? (y/n): ").strip().lower()
                    if show_detail == 'y':
                        print("\n可用的模型:")
                        for i, model in enumerate(models, 1):
                            print(f"  {i}. {model.__name__}")
                        try:
                            idx = int(input("\n输入序号: ").strip())
                            if 1 <= idx <= len(models):
                                show_model_details(models[idx - 1])
                        except:
                            print("❌ 无效输入")
            elif choice == '4':
                interactive_mode()
            elif choice == '5':
                check_specific_models()
            elif choice == '6':
                # 全面检查
                list_model_files()
                list_database_tables()
                list_all_models()
                check_specific_models()
            elif choice == '0':
                print("\n再见!")
                break
            else:
                print("❌ 无效选项")
    
    print("\n" + "=" * 70 + "\n")

if __name__ == "__main__":
    main()