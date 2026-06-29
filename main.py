import datetime
import functools

def log_request_middleware(func):

    @functools.wraps(func)
    def wrapper(method, url, *args, **kwargs):
        vreme_slanja = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        log_zapis = f"[{vreme_slanja}] Tip: {method} | Server: {url}\n"
        with open("log.txt", "a", encoding="utf-8") as f:
            f.write(log_zapis)

        return func(method, url, *args, **kwargs)

    return wrapper

@log_request_middleware
def posalji_zahtev(method, url, data=None):
    print(f"Izvršeno slanje: {method} zahtev poslat na {url}")


if __name__ == "__main__":
    posalji_zahtev("GET", "https://api.example.com/users")
    posalji_zahtev("POST", "https://api.example.com/login", data={"user": "admin"})
