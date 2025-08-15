#!/usr/bin/env python3
"""
Simple API test script for Movie Recommendation API
Run this after starting the server to verify all endpoints work
"""

import requests
import json
import time

BASE_URL = "http://localhost:8000/api/v1"

def test_health():
    """Test health check endpoint"""
    print("🏥 Testing Health Check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health check passed: {data['status']}")
            print(f"   Database: {data['database_status']}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {str(e)}")
        return False

def test_genres():
    """Test genres endpoint"""
    print("\n🎭 Testing Genres...")
    try:
        response = requests.get(f"{BASE_URL}/genres")
        if response.status_code == 200:
            genres = response.json()
            print(f"✅ Found {len(genres)} genres:")
            for genre in genres:
                print(f"   - {genre}")
            return True
        else:
            print(f"❌ Genres failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Genres error: {str(e)}")
        return False

def test_random_movies():
    """Test random movies endpoint"""
    print("\n🎲 Testing Random Movies...")
    try:
        response = requests.get(f"{BASE_URL}/movies/random?limit=5")
        if response.status_code == 200:
            data = response.json()
            movies = data['movies']
            print(f"✅ Got {len(movies)} random movies:")
            for movie in movies[:3]:  # Show first 3
                print(f"   - {movie['title']} ({movie['year']}) - {movie['genre']}")
            return True
        else:
            print(f"❌ Random movies failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Random movies error: {str(e)}")
        return False

def test_random_by_genre():
    """Test random movies by genre"""
    print("\n🎬 Testing Random Movies by Genre...")
    try:
        response = requests.get(f"{BASE_URL}/movies/random/Action?limit=3")
        if response.status_code == 200:
            data = response.json()
            movies = data['movies']
            print(f"✅ Got {len(movies)} random Action movies:")
            for movie in movies:
                print(f"   - {movie['title']} ({movie['year']}) - Rating: {movie['rating']}")
            return True
        else:
            print(f"❌ Random by genre failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Random by genre error: {str(e)}")
        return False

def test_search():
    """Test movie search"""
    print("\n🔍 Testing Movie Search...")
    try:
        response = requests.get(f"{BASE_URL}/movies/search?query=matrix&limit=5")
        if response.status_code == 200:
            data = response.json()
            movies = data['movies']
            print(f"✅ Search for 'matrix' found {len(movies)} movies:")
            for movie in movies:
                print(f"   - {movie['title']} ({movie['year']}) - {movie['genre']}")
            return True
        else:
            print(f"❌ Search failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Search error: {str(e)}")
        return False

def test_movie_details():
    """Test movie details endpoint"""
    print("\n📖 Testing Movie Details...")
    try:
        response = requests.get(f"{BASE_URL}/movies/1")
        if response.status_code == 200:
            movie = response.json()
            print(f"✅ Movie details for ID 1:")
            print(f"   Title: {movie['title']}")
            print(f"   Genre: {movie['genre']}")
            print(f"   Year: {movie['year']}")
            print(f"   Rating: {movie['rating']}")
            print(f"   Director: {movie['director']}")
            return True
        else:
            print(f"❌ Movie details failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Movie details error: {str(e)}")
        return False

def main():
    """Run all API tests"""
    print("🧪 Movie Recommendation API - Test Suite")
    print("=" * 50)
    
    # Wait a moment for server to be ready
    print("⏳ Waiting for server to be ready...")
    time.sleep(2)
    
    tests = [
        test_health,
        test_genres,
        test_random_movies,
        test_random_by_genre,
        test_search,
        test_movie_details
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        time.sleep(0.5)  # Small delay between tests
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! API is working correctly.")
    else:
        print("⚠️  Some tests failed. Check the server logs.")
    
    return passed == total

if __name__ == "__main__":
    main() 