"""
Mini-12306 后端API测试脚本（无URL前缀版本）
适用于蓝图注册时没有使用 url_prefix 的情况
"""

import requests
import json

# 后端服务地址
BASE_URL = "http://127.0.0.1:5000"

def test_connection():
    """测试服务是否可连接"""
    print("=" * 50)
    print("测试1: 检查服务连接")
    print("=" * 50)
    try:
        response = requests.get(f"{BASE_URL}/stations", timeout=5)
        print(f"✅ 服务连接成功！")
        print(f"状态码: {response.status_code}")
        return True
    except requests.exceptions.ConnectionError:
        print(f"❌ 连接失败！请确保后端服务正在运行")
        return False
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

def test_query_stations():
    """测试查询车站接口"""
    print("\n" + "=" * 50)
    print("测试2: 查询所有车站")
    print("=" * 50)
    try:
        # 注意：这里没有 /api/query 前缀
        response = requests.get(f"{BASE_URL}/stations")
        print(f"请求URL: {response.url}")
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ 接口调用成功！")
            print(f"返回数据: {json.dumps(data, ensure_ascii=False, indent=2)}")
        else:
            print(f"⚠️  接口返回状态码: {response.status_code}")
            print(f"响应内容: {response.text}")
    except Exception as e:
        print(f"❌ 错误: {e}")

def test_query_trains():
    """测试查询列车接口"""
    print("\n" + "=" * 50)
    print("测试3: 查询列车")
    print("=" * 50)
    
    params = {
        'from': '北京',
        'to': '上海',
        'date': '2025-11-20T00:00:00Z'
    }
    
    try:
        # 注意：这里没有 /api/query 前缀
        response = requests.get(f"{BASE_URL}/trains/query_train", params=params)
        print(f"请求URL: {response.url}")
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ 接口调用成功！")
            print(f"返回数据: {json.dumps(data, ensure_ascii=False, indent=2)}")
        else:
            print(f"⚠️  接口返回状态码: {response.status_code}")
            print(f"响应内容: {response.text}")
    except Exception as e:
        print(f"❌ 错误: {e}")

def test_query_tickets():
    """测试查询车票接口（需要登录token）"""
    print("\n" + "=" * 50)
    print("测试4: 查询车票（需要登录）")
    print("=" * 50)
    
    print("⚠️  此接口需要JWT token，暂时跳过")
    print("提示: 需要先实现登录功能获取token后才能测试")

def main():
    print("\n")
    print("*" * 50)
    print("  Mini-12306 后端API测试（无前缀版本）")
    print("*" * 50)
    print("\n请确保后端服务已启动: flask run\n")
    
    # 测试连接
    if not test_connection():
        print("\n❌ 服务未启动或无法连接，测试终止")
        return
    
    # 测试各个接口
    test_query_stations()
    test_query_trains()
    test_query_tickets()
    
    print("\n" + "=" * 50)
    print("测试完成！")
    print("=" * 50)
    print("\n提示:")
    print("- 如果看到404错误，检查路由是否正确")
    print("- 如果返回空数据，说明数据库中还没有数据")
    print("- 需要先添加测试数据才能看到完整结果")
    print("\n")

if __name__ == "__main__":
    try:
        import requests
    except ImportError:
        print("❌ 请先安装 requests 库:")
        print("pip install requests")
        exit(1)
    
    main()