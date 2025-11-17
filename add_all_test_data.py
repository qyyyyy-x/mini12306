"""
Mini-12306 完整测试数据添加工具
包括：车站、列车、列车站点关系、乘客、订单、车票
"""

from datetime import datetime, timedelta
from decimal import Decimal
import random
from app import create_app, db
from app.models.station_lib import Station
from app.models.train_lib import Train
from app.models.train_station_lib import TrainStation
from app.models.passenger_lib import Passenger
from app.models.order_lib import Order
from app.models.ticket_lib import Ticket
from werkzeug.security import generate_password_hash

def add_stations():
    """添加车站数据"""
    print("\n" + "=" * 70)
    print("1. 添加车站数据")
    print("=" * 70)
    
    stations_data = [
        {'name': '北京南', 'pinyin': 'beijingnan', 'province': '北京', 'city': '北京', 'district': '丰台区'},
        {'name': '上海虹桥', 'pinyin': 'shanghaihongqiao', 'province': '上海', 'city': '上海', 'district': '闵行区'},
        {'name': '广州南', 'pinyin': 'guangzhounan', 'province': '广东', 'city': '广州', 'district': '番禺区'},
        {'name': '深圳北', 'pinyin': 'shenzhenbei', 'province': '广东', 'city': '深圳', 'district': '龙华区'},
        {'name': '杭州东', 'pinyin': 'hangzhoudong', 'province': '浙江', 'city': '杭州', 'district': '江干区'},
        {'name': '南京南', 'pinyin': 'nanjingnan', 'province': '江苏', 'city': '南京', 'district': '雨花台区'},
        {'name': '武汉', 'pinyin': 'wuhan', 'province': '湖北', 'city': '武汉', 'district': '武昌区'},
        {'name': '成都东', 'pinyin': 'chengdudong', 'province': '四川', 'city': '成都', 'district': '成华区'},
        {'name': '西安北', 'pinyin': 'xianbei', 'province': '陕西', 'city': '西安', 'district': '未央区'},
        {'name': '郑州东', 'pinyin': 'zhengzhoudong', 'province': '河南', 'city': '郑州', 'district': '郑东新区'},
        {'name': '天津西', 'pinyin': 'tianjinxi', 'province': '天津', 'city': '天津', 'district': '红桥区'},
        {'name': '济南西', 'pinyin': 'jinanxi', 'province': '山东', 'city': '济南', 'district': '槐荫区'},
        {'name': '长沙南', 'pinyin': 'changshanan', 'province': '湖南', 'city': '长沙', 'district': '雨花区'},
        {'name': '南昌西', 'pinyin': 'nanchangxi', 'province': '江西', 'city': '南昌', 'district': '红谷滩区'},
        {'name': '福州南', 'pinyin': 'fuzhounan', 'province': '福建', 'city': '福州', 'district': '仓山区'},
    ]
    
    added = 0
    for data in stations_data:
        if not Station.query.filter_by(name=data['name']).first():
            station = Station(
                name=data['name'],
                pinyin=data['pinyin'],
                province=data['province'],
                city=data['city'],
                district=data['district'],
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            db.session.add(station)
            print(f"✅ {data['name']:<12} {data['city']:<8} {data['province']}")
            added += 1
        else:
            print(f"⚠️  {data['name']:<12} 已存在")
    
    try:
        db.session.commit()
        print(f"\n✅ 成功添加 {added} 个车站")
        return True
    except Exception as e:
        db.session.rollback()
        print(f"\n❌ 添加失败: {e}")
        return False

def add_trains():
    """添加列车数据"""
    print("\n" + "=" * 70)
    print("2. 添加列车数据")
    print("=" * 70)
    
    # 确保车站已添加
    beijing = Station.query.filter_by(name='北京南').first()
    shanghai = Station.query.filter_by(name='上海虹桥').first()
    
    if not beijing or not shanghai:
        print("❌ 请先添加车站数据")
        return False
    
    trains_data = [
        {
            'train_no': 'G1',
            'departure_station': '北京南',
            'arrival_station': '上海虹桥',
            'departure_time': datetime.now().replace(hour=8, minute=0, second=0),
            'arrival_time': datetime.now().replace(hour=12, minute=30, second=0),
            'effective_time': datetime.now(),
            'expiration_time': datetime.now() + timedelta(days=30),
        },
        {
            'train_no': 'G2',
            'departure_station': '上海虹桥',
            'arrival_station': '北京南',
            'departure_time': datetime.now().replace(hour=9, minute=0, second=0),
            'arrival_time': datetime.now().replace(hour=13, minute=30, second=0),
            'effective_time': datetime.now(),
            'expiration_time': datetime.now() + timedelta(days=30),
        },
        {
            'train_no': 'G7',
            'departure_station': '北京南',
            'arrival_station': '杭州东',
            'departure_time': datetime.now().replace(hour=7, minute=30, second=0),
            'arrival_time': datetime.now().replace(hour=13, minute=0, second=0),
            'effective_time': datetime.now(),
            'expiration_time': datetime.now() + timedelta(days=30),
        },
        {
            'train_no': 'G101',
            'departure_station': '北京南',
            'arrival_station': '广州南',
            'departure_time': datetime.now().replace(hour=10, minute=0, second=0),
            'arrival_time': datetime.now().replace(hour=18, minute=30, second=0),
            'effective_time': datetime.now(),
            'expiration_time': datetime.now() + timedelta(days=30),
        },
        {
            'train_no': 'D3001',
            'departure_station': '北京南',
            'arrival_station': '西安北',
            'departure_time': datetime.now().replace(hour=6, minute=30, second=0),
            'arrival_time': datetime.now().replace(hour=11, minute=0, second=0),
            'effective_time': datetime.now(),
            'expiration_time': datetime.now() + timedelta(days=30),
        },
    ]
    
    added = 0
    for data in trains_data:
        if not Train.query.filter_by(train_no=data['train_no']).first():
            train = Train(
                train_no=data['train_no'],
                departure_station=data['departure_station'],
                arrival_station=data['arrival_station'],
                departure_time=data['departure_time'],
                arrival_time=data['arrival_time'],
                effective_time=data['effective_time'],
                expiration_time=data['expiration_time'],
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            db.session.add(train)
            print(f"✅ {data['train_no']:<8} {data['departure_station']:>10} → {data['arrival_station']:<10}")
            added += 1
        else:
            print(f"⚠️  {data['train_no']:<8} 已存在")
    
    try:
        db.session.commit()
        print(f"\n✅ 成功添加 {added} 个列车")
        return True
    except Exception as e:
        db.session.rollback()
        print(f"\n❌ 添加失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def add_train_stations():
    """添加列车-车站关系（经停站点）"""
    print("\n" + "=" * 70)
    print("3. 添加列车经停站点")
    print("=" * 70)
    
    # G1: 北京南 → 上海虹桥（经停天津西、济南西、南京南）
    g1_stations = [
        {'train_no': 'G1', 'station_name': '北京南', 'index': 0, 'price': Decimal('0'), 
         'departure_time': datetime.now().replace(hour=8, minute=0, second=0), 'arrival_time': None},
        {'train_no': 'G1', 'station_name': '天津西', 'index': 1, 'price': Decimal('54.5'),
         'departure_time': datetime.now().replace(hour=8, minute=35, second=0),
         'arrival_time': datetime.now().replace(hour=8, minute=33, second=0)},
        {'train_no': 'G1', 'station_name': '济南西', 'index': 2, 'price': Decimal('184.5'),
         'departure_time': datetime.now().replace(hour=10, minute=5, second=0),
         'arrival_time': datetime.now().replace(hour=10, minute=3, second=0)},
        {'train_no': 'G1', 'station_name': '南京南', 'index': 3, 'price': Decimal('443.5'),
         'departure_time': datetime.now().replace(hour=11, minute=45, second=0),
         'arrival_time': datetime.now().replace(hour=11, minute=43, second=0)},
        {'train_no': 'G1', 'station_name': '上海虹桥', 'index': 4, 'price': Decimal('553'),
         'departure_time': None, 'arrival_time': datetime.now().replace(hour=12, minute=30, second=0)},
    ]
    
    # G2: 上海虹桥 → 北京南
    g2_stations = [
        {'train_no': 'G2', 'station_name': '上海虹桥', 'index': 0, 'price': Decimal('0'),
         'departure_time': datetime.now().replace(hour=9, minute=0, second=0), 'arrival_time': None},
        {'train_no': 'G2', 'station_name': '南京南', 'index': 1, 'price': Decimal('134.5'),
         'departure_time': datetime.now().replace(hour=10, minute=15, second=0),
         'arrival_time': datetime.now().replace(hour=10, minute=13, second=0)},
        {'train_no': 'G2', 'station_name': '济南西', 'index': 2, 'price': Decimal('393.5'),
         'departure_time': datetime.now().replace(hour=12, minute=10, second=0),
         'arrival_time': datetime.now().replace(hour=12, minute=8, second=0)},
        {'train_no': 'G2', 'station_name': '北京南', 'index': 3, 'price': Decimal('553'),
         'departure_time': None, 'arrival_time': datetime.now().replace(hour=13, minute=30, second=0)},
    ]
    
    # G7: 北京南 → 杭州东
    g7_stations = [
        {'train_no': 'G7', 'station_name': '北京南', 'index': 0, 'price': Decimal('0'),
         'departure_time': datetime.now().replace(hour=7, minute=30, second=0), 'arrival_time': None},
        {'train_no': 'G7', 'station_name': '南京南', 'index': 1, 'price': Decimal('443.5'),
         'departure_time': datetime.now().replace(hour=11, minute=15, second=0),
         'arrival_time': datetime.now().replace(hour=11, minute=13, second=0)},
        {'train_no': 'G7', 'station_name': '杭州东', 'index': 2, 'price': Decimal('538'),
         'departure_time': None, 'arrival_time': datetime.now().replace(hour=13, minute=0, second=0)},
    ]
    
    all_train_stations = g1_stations + g2_stations + g7_stations
    
    added = 0
    for data in all_train_stations:
        # 检查是否已存在（使用复合主键）
        existing = TrainStation.query.filter_by(
            train_no=data['train_no'],
            station_name=data['station_name']
        ).first()
        
        if not existing:
            train_station = TrainStation(
                train_no=data['train_no'],
                station_name=data['station_name'],
                index=data['index'],
                price=data['price'],
                departure_time=data['departure_time'],
                arrival_time=data['arrival_time'],
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            db.session.add(train_station)
            print(f"✅ {data['train_no']:<8} 站{data['index']} {data['station_name']:<12} ¥{data['price']}")
            added += 1
    
    try:
        db.session.commit()
        print(f"\n✅ 成功添加 {added} 个经停站点")
        return True
    except Exception as e:
        db.session.rollback()
        print(f"\n❌ 添加失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def add_passengers():
    """添加测试乘客"""
    print("\n" + "=" * 70)
    print("4. 添加测试乘客")
    print("=" * 70)
    
    passengers_data = [
        {
            'name': '张三',
            'account': 'zhangsan',
            'password': '123456',
            'id_card_no': '110101199001011234',
            'mobile_no': '13800138001',
            'bank_card_no': '6222021234567890123',
            'state': 1,  # 1=正常
            'member_type': 1,  # 1=普通会员
        },
        {
            'name': '李四',
            'account': 'lisi',
            'password': '123456',
            'id_card_no': '110101199002021234',
            'mobile_no': '13800138002',
            'bank_card_no': '6222021234567890124',
            'state': 1,
            'member_type': 2,  # 2=VIP会员
        },
        {
            'name': '王五',
            'account': 'wangwu',
            'password': '123456',
            'id_card_no': '110101199003031234',
            'mobile_no': '13800138003',
            'bank_card_no': '6222021234567890125',
            'state': 1,
            'member_type': 1,
        },
    ]
    
    added = 0
    for data in passengers_data:
        if not Passenger.query.filter_by(account=data['account']).first():
            passenger = Passenger(
                name=data['name'],
                account=data['account'],
                password_digest=generate_password_hash(data['password']),
                id_card_no=data['id_card_no'],
                mobile_no=data['mobile_no'],
                bank_card_no=data['bank_card_no'],
                state=data['state'],
                member_type=data['member_type'],
                last_login_time=datetime.now(),
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            db.session.add(passenger)
            print(f"✅ {data['name']:<6} 账号: {data['account']:<10} 手机: {data['mobile_no']}")
            added += 1
        else:
            print(f"⚠️  {data['account']:<10} 已存在")
    
    try:
        db.session.commit()
        print(f"\n✅ 成功添加 {added} 个乘客")
        print(f"提示: 所有测试账号密码都是 123456")
        return True
    except Exception as e:
        db.session.rollback()
        print(f"\n❌ 添加失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def show_statistics():
    """显示数据统计"""
    print("\n" + "=" * 70)
    print("数据统计")
    print("=" * 70)
    
    try:
        print(f"\n📊 数据库统计:")
        print(f"  车站 (Station):           {Station.query.count()} 个")
        print(f"  列车 (Train):             {Train.query.count()} 趟")
        print(f"  列车站点 (TrainStation):  {TrainStation.query.count()} 个")
        print(f"  乘客 (Passenger):         {Passenger.query.count()} 人")
        print(f"  订单 (Order):             {Order.query.count()} 单")
        print(f"  车票 (Ticket):            {Ticket.query.count()} 张")
        
        # 显示一些样例数据
        if Train.query.count() > 0:
            print(f"\n🚄 列车示例:")
            trains = Train.query.limit(5).all()
            for train in trains:
                print(f"  {train.train_no:<8} {train.departure_station} → {train.arrival_station}")
        
        if Passenger.query.count() > 0:
            print(f"\n👤 乘客示例:")
            passengers = Passenger.query.limit(3).all()
            for p in passengers:
                print(f"  {p.name:<8} 账号: {p.account:<12} 手机: {p.mobile_no}")
                
    except Exception as e:
        print(f"❌ 统计失败: {e}")

def clear_all_data():
    """清空所有数据"""
    print("\n⚠️  警告: 这将清空所有数据!")
    confirm = input("确认清空? (输入 YES 确认): ").strip()
    
    if confirm != 'YES':
        print("操作已取消")
        return
    
    try:
        # 先删除有外键关系的表
        Ticket.query.delete()
        Order.query.delete()
        TrainStation.query.delete()
        Passenger.query.delete()
        Train.query.delete()
        Station.query.delete()
        
        db.session.commit()
        print("✅ 所有数据已清空")
    except Exception as e:
        db.session.rollback()
        print(f"❌ 清空失败: {e}")

def main():
    """主函数"""
    print("\n" + "*" * 70)
    print("  Mini-12306 测试数据管理工具")
    print("*" * 70)
    
    app = create_app()
    
    with app.app_context():
        while True:
            print("\n" + "="*70)
            print("请选择操作:")
            print("="*70)
            print("1. 添加车站数据 (15个主要车站)")
            print("2. 添加列车数据 (5趟列车)")
            print("3. 添加列车经停站点")
            print("4. 添加测试乘客 (3个)")
            print("5. 一键添加所有数据 (推荐)")
            print("6. 查看数据统计")
            print("7. 清空所有数据 (危险)")
            print("0. 退出")
            
            choice = input("\n输入选项 (0-7): ").strip()
            
            if choice == '1':
                add_stations()
                show_statistics()
            
            elif choice == '2':
                add_trains()
                show_statistics()
            
            elif choice == '3':
                add_train_stations()
                show_statistics()
            
            elif choice == '4':
                add_passengers()
                show_statistics()
            
            elif choice == '5':
                print("\n开始添加所有测试数据...")
                success = True
                success = add_stations() and success
                success = add_trains() and success
                success = add_train_stations() and success
                success = add_passengers() and success
                
                if success:
                    show_statistics()
                    print("\n" + "="*70)
                    print("✅ 所有数据添加完成!")
                    print("="*70)
                    print("\n下一步:")
                    print("1. 启动 Flask 服务: flask run")
                    print("2. 测试 API: python test_api_no_prefix.py")
                    print("3. 浏览器访问: http://127.0.0.1:5000/stations")
                    print("\n测试账号:")
                    print("  账号: zhangsan  密码: 123456")
                    print("  账号: lisi      密码: 123456")
                    print("  账号: wangwu    密码: 123456")
                else:
                    print("\n❌ 部分数据添加失败，请检查错误信息")
            
            elif choice == '6':
                show_statistics()
            
            elif choice == '7':
                clear_all_data()
                show_statistics()
            
            elif choice == '0':
                print("\n再见! 👋\n")
                break
            
            else:
                print("❌ 无效选项")
    
    print("=" * 70 + "\n")

if __name__ == "__main__":
    main()
