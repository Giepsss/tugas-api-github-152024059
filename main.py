import requests


def ambil_user(username):
    url = f"https://api.github.com/users/{username}"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json()
        return None
    except requests.RequestException:
        return None


def ambil_repo(username):
    url = f"https://api.github.com/users/{username}/repos"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return data if isinstance(data, list) else None
        return None
    except requests.RequestException:
        return None


def tampilkan_profil(data):
    print("\n=== PROFIL GITHUB ===")
    print(f"Username (login) : {data.get('login')}")
    print(f"Nama             : {data.get('name') or '-'}")
    print(f"Public Repos     : {data.get('public_repos')}")
    print(f"Followers        : {data.get('followers')}")
    print(f"Following        : {data.get('following')}")
    print(f"Dibuat pada      : {data.get('created_at')}")


def main():
    username = input("Masukkan username GitHub: ").strip()
    if not username:
        print("Username tidak boleh kosong.")
        return

    user_data = ambil_user(username)
    if user_data is None:
        print(f"User '{username}' tidak ditemukan atau gagal mengambil data.")
        return

    tampilkan_profil(user_data)

    repos = ambil_repo(username)
    print("\n=== 5 REPOSITORY PERTAMA ===")
    if not repos:
        print("Tidak ada repository publik atau gagal mengambil daftar repository.")
        return

    for idx, repo in enumerate(repos[:5], start=1):
        nama_repo = repo.get("name", "-")
        bahasa = repo.get("language") or "Tidak diketahui"
        print(f"{idx}. {nama_repo} ({bahasa})")


if __name__ == "__main__":
    main()