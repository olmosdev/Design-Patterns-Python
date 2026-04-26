import http
from abc import ABC, abstractmethod
import http.client

# Subject
class Request(ABC):
    @abstractmethod
    def get(self, id: int):
        pass

# Real Subject
class GetRequest(Request):
    def __init__(self, domain: str, path: str):
        self.__domain = domain
        self.__path = path

    def get(self, id: int):
        print(f"GetRequest: Fetching data for ID {id} from {self.__domain}/{self.__path}")
        conn = http.client.HTTPSConnection(self.__domain)
        conn.request("GET", f"/{self.__path}/{id}")
        response = conn.getresponse()

        if response.status == http.HTTPStatus.OK: # 200
            data = response.read()
            return data.decode('utf-8')
        else:
            print(f"GetRequest: Failed to fetch data. Status code: {response.status}")
        conn.close()

# Proxy
class CacheGetRequest(Request):
    def __init__(self, get_request: GetRequest):
        self.__get_request = get_request
        self.__cache = {}

    def get(self, id: int):
        if id in self.__cache:
            print(f"CacheGetRequest: Returning cached data for ID {id}")
            return self.__cache[id]
        
        print(f"CacheGetRequest: No cached data for ID {id}. Fetching from GetRequest.")
        data = self.__get_request.get(id)
        self.__cache[id] = data
        return data

get_request = GetRequest("jsonplaceholder.typicode.com", "posts")
print(get_request.get(1))
print(get_request.get(1))
print()

cache_get_request = CacheGetRequest(get_request)
print(cache_get_request.get(1))
print(cache_get_request.get(1))
print(cache_get_request.get(1))
print(cache_get_request.get(2))
print(cache_get_request.get(3))
print(cache_get_request.get(2))

