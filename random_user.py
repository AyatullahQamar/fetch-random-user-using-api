import requests
def get_random_users():
        url="https://api.freeapi.app/api/v1/public/randomusers/user/random"
        response=requests.get(url)
        data=response.json()
        if data["success"] and "data" in data:
                userdata=data["data"]
                username=userdata["login"]["username"]
                country=userdata["location"]["country"]
                return username,country
        else:
            raise Exception("Faild to fetch userdata")


def main():
       try:
            username,country=get_random_users()
            print(f"Username : {username} \nCountry : {country} ")

       except Exception as e:
              print(str(e))
            







if __name__=="__main__":
       main()