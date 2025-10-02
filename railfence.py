def _get_rail_indices(text_length, key):

    if key <= 1 or key >= text_length:
        return [(0, i) for i in range(text_length)]

    path = []
    row, col = 0, 0
    down = True  # 지그재그 방향 설정

    for _ in range(text_length):
        path.append((row, col))
        
        # 지그재그 방향 전환
        if down:
            row += 1
            if row == key - 1:
                down = False
        else:
            row -= 1
            if row == 0:
                down = True
        
        col += 1
    
    return path

def rail_fence_encrypt(plaintext, key):

    text = plaintext.replace(' ', '').upper()  # 평문
    n = len(text)
    path = _get_rail_indices(n, key)

    # 1. 지그재그 경로를 따라 문자 배치
    rails = [['\n' for _ in range(n)] for _ in range(key)]
    for i, (r, c) in enumerate(path):
        rails[r][c] = text[i]

    # 2. Rail(가로) 순서대로 리딩
    ciphertext = ""
    for r in range(key):
        for c in range(n):
            if rails[r][c] != '\n':
                ciphertext += rails[r][c]

    return ciphertext

def rail_fence_decrypt(ciphertext, key):

    n = len(ciphertext)
    path = _get_rail_indices(n, key)

    # 1. 예상 경로 마킹
    marker_map = [['\n' for _ in range(n)] for _ in range(key)]
    for r, c in path:
        marker_map[r][c] = '*'

    # 2. 마킹 위치에 암호문 기입
    idx = 0
    for r in range(key):
        for c in range(n):
            if marker_map[r][c] == '*':
                marker_map[r][c] = ciphertext[idx]
                idx += 1
    
    # 3. 평문 추출
    decrypted_text = ""
    for r, c in path:
        decrypted_text += marker_map[r][c]
                
    return decrypted_text

# 실행
plaintext = "Cipher Crypto"
key = 3 # Rail 값

# 암호화
ciphertext = rail_fence_encrypt(plaintext, key)
print(f"평 문 : {plaintext.replace(' ', '').upper()}")
print(f"암호화 키: {key}")
print(f"암호문: {ciphertext}")

# 복호화
decrypted_text = rail_fence_decrypt(ciphertext, key)
print(f"복호화평문: {decrypted_text}")