"""무료 프로그램 다운로드 페이지 만들기 (배포 때 실행).
한국어 /ko/download/ + 영어 공용 /en/download/ (미국·그 밖의 모든 나라는 영어 공용 한 벌로 연결 — 나라마다 복사하지 않음).
- 프로그램 정보: 아래 APPS (버전·파일·크기·SHA-256). 새 릴리스를 내면 여기만 고치면 된다.
- 틀: 배포본 /ko/guide/unemployment-benefit.html 의 머리(광고·분석 태그·글꼴·스타일)
- 그림: overlay/assets/dl/*.webp
- 결과: _site/{ko,en}/download/index.html, screen-recorder.html, calendar.html + sitemap.xml 추가
설치 파일은 GitHub Releases(85hongdongwoo-sys/honglifecalc)에서 바로 받는다."""
import html, json, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else '_site'
B = 'https://honglifecalc.com'
REL = 'https://github.com/85hongdongwoo-sys/honglifecalc/releases/download/'
TPL = os.path.join(root, 'ko', 'guide', 'unemployment-benefit.html')
TODAY = '2026-12-18'
esc = lambda s: html.escape(s, quote=True)

APPS = {
    'screen-recorder': {
        'tag': 'screenrec-v0.1.0', 'ver': '0.1.0', 'date': '2026-12-18', 'img': 'sr',
        'files': [
            ('win', 'Hong.Life.Screen.Recorder_0.1.0_x64-setup.exe', 1202380, 'e6cbdd9b3417f6b48901c1bc324e763ccf0c5a2d95214df31a21961f83ec82ce'),
            ('winmsi', 'Hong.Life.Screen.Recorder_0.1.0_x64_en-US.msi', 1732608, '16f227811205fd778a0274eb64884de0407f88825f86094e63b427d5631f0a55'),
            ('mac', 'Hong.Life.Screen.Recorder_0.1.0_universal.dmg', 3179680, 'fda0e7d3b18b50d1dccf6bcd398cadfe3c9e0e4d907d43040a25f898c97b5bd0'),
        ],
        'os': 'Windows 10, Windows 11, macOS', 'cat': 'MultimediaApplication',
    },
    'video-editor': {
        'tag': 'videoedit-v0.1.0', 'ver': '0.1.0', 'date': '2026-12-18', 'img': 've',
        'files': [
            ('win', 'Hong.Life.Video.Editor_0.1.0_x64-setup.exe', 45549119, 'cb8c8a1c2b20a03d1f680e05942b0af549c379fd0891c2eebd9e537b77d75267'),
            ('winmsi', 'Hong.Life.Video.Editor_0.1.0_x64_en-US.msi', 60784640, '0cf868db9fd2b82c4d08dea8c7c6527e263f7a27a6cbc416038974f88b9c1e97'),
            ('mac', 'Hong.Life.Video.Editor_0.1.0_universal.dmg', 25601990, 'ac16c7c8df93c027775dad2b3aef3ff26e230e865f37bcbe2abb8936992809df'),
        ],
        'os': 'Windows 10, Windows 11, macOS', 'cat': 'MultimediaApplication',
    },
    'voice-recorder': {
        'tag': 'voicerec-v0.1.0', 'ver': '0.1.0', 'date': '2026-12-18', 'img': 'vr',
        'files': [
            ('win', 'Hong.Life.Voice.Recorder_0.1.0_x64-setup.exe', 1241407, '5b6ac07f231edd4750b98c1d7ba2af87bd20195927ce520cce69274cc15e2992'),
            ('winmsi', 'Hong.Life.Voice.Recorder_0.1.0_x64_en-US.msi', 1794048, '74f971d39d9c81d8c5836b5aa96171ccc1c7be87f46f653e4a3291a5c46574e5'),
            ('mac', 'Hong.Life.Voice.Recorder_0.1.0_universal.dmg', 3660295, '2a3f954e9ac1badb9a1459a5fa60b42338f3b7346049d4e92046003cff726bd8'),
        ],
        'os': 'Windows 10, Windows 11, macOS', 'cat': 'MultimediaApplication',
    },
    'calendar': {
        'tag': 'calendar-v0.1.1', 'ver': '0.1.1', 'date': '2026-12-17', 'img': 'cal',
        'files': [
            ('win', 'Hong.Life.Calendar_0.1.1_x64-setup.exe', 1240650, '46ee91d813bfdfde979ad9f40a24d2bba4933328b59d3aea6f8629d418d3139c'),
            ('winmsi', 'Hong.Life.Calendar_0.1.1_x64_en-US.msi', 1794048, '9d3fe5723816bf68434f3d443a0fda58dd490a99a9180688556a8c66fd6b6c4f'),
            ('mac', 'Hong.Life.Calendar_0.1.1_universal.dmg', 3918655, '8cfc6f72dd0d1c907d695c31ea23da00e02f7c38e6ab3c661522d6c28b52c68e'),
            ('android', 'HongLifeCalendar-android.apk', 19126032, 'e331dd19953755b042cf2d99a36ce9fd32da3beb4201b450545e6b57a91312ee'),
        ],
        'os': 'Windows 10, Windows 11, macOS, Android', 'cat': 'ProductivityApplication',
    },
}

def mb(n):
    return f'{n / 1e6:.1f} MB'

# ---------------- 글 (한국어 / 영어) ----------------
T = {
 'ko': {
  'site': '홍라이프 계산기', 'home': '/ko/', 'hub': '무료 프로그램', 'lang': 'ko', 'loc': 'ko_KR',
  'osname': {'win': '윈도우', 'winmsi': '윈도우 (MSI, 회사·학교 배포용)', 'mac': '맥 (인텔·애플 칩)', 'android': '안드로이드 (APK)'},
  'btn': {'win': '윈도우용 받기', 'mac': '맥용 받기', 'android': '안드로이드용 받기'},
  'files': '모든 설치 파일', 'size': '크기', 'ver': '버전', 'sha': '파일 확인값(SHA-256)', 'free': '무료 · 광고 없음 · 회원가입 없음',
  'other': '다른 무료 프로그램', 'released': '출시', 'filecol': '파일 · 파일 확인값(SHA-256)',
  'foot': '<div><a href="/ko/">홍라이프 계산기</a> · <a href="/ko/download/">무료 프로그램</a> · <a href="/ko/about.html">사이트 소개</a> · <a href="/ko/privacy.html">개인정보처리방침</a> · <a href="/ko/about.html#contact">문의</a></div>'
          '<div>설치 파일은 GitHub(코드 저장 서비스)의 홍라이프 저장소에서 바로 내려받아요.</div>',
  'index': {
    'title': '무료 프로그램 다운로드 | 녹음·화면 녹화·동영상 편집',
    'desc': '홍라이프가 만든 무료 설치 프로그램이에요. 화면 녹화, 동영상 편집, 녹음, 달력 프로그램을 윈도우·맥(달력은 안드로이드도)용으로 받을 수 있어요. 광고·회원가입 없음.',
    'h1': '<b>무료 프로그램</b> 다운로드',
    'lead': '웹 계산기·도구 말고, 컴퓨터에 설치해서 쓰는 홍라이프 프로그램이에요. 모두 무료이고 광고와 회원가입이 없어요. 만든 자료는 인터넷으로 보내지 않고 내 기기에만 저장돼요.',
  },
  'screen-recorder': {
    'name': '홍라이프 화면 녹화',
    'title': '화면 녹화 프로그램 무료 다운로드, 워터마크 없이',
    'desc': '윈도우·맥용 무료 화면 녹화 프로그램이에요. 전체 화면·창 녹화, 시스템 소리와 마이크를 함께 녹음하고, 시간 제한·워터마크가 없어요. 설치 파일 1.2MB.',
    'h1': '<b>화면 녹화 프로그램</b> 무료 다운로드 (윈도우·맥)',
    'lead': '강의·회의·게임·프로그램 사용법을 녹화하는 무료 프로그램이에요. 시간 제한과 워터마크가 없고, 녹화한 영상은 내 컴퓨터의 동영상 폴더에 바로 저장돼요.',
    'sum': ['전체 화면이나 창 하나를 골라 녹화', '<b>시스템 소리</b>와 <b>마이크</b>를 함께 녹음 (마이크 고르기 가능)', '<b>시간 제한·워터마크 없음</b>, 일시정지·이어서 녹화', '녹화하면 창이 자동으로 내려가고 단축키 <b>Ctrl+Alt+R</b>로 끝내기', 'MP4로 저장 (지원 안 되는 컴퓨터는 WEBM)', '설치 파일 <b>1.2MB</b>, 인터넷으로 영상을 보내지 않음'],
    'body': '''
<section class="card"><h2 id="s1">이렇게 생겼어요</h2>
<figure><img src="/assets/dl/sr-ko-1.webp" width="560" height="900" loading="lazy" alt="홍라이프 화면 녹화 프로그램 화면: 녹화 시작·일시정지·끝내기 버튼, 화면 소리·마이크 녹음 설정, 해상도·초당 프레임·저장 형식, 저장 위치" style="max-width:360px"><figcaption>프로그램 첫 화면 · 녹화 설정과 저장 위치가 한 화면에 있어요</figcaption></figure>
<figure><img src="/assets/dl/sr-ko-2.webp" width="532" height="457" loading="lazy" alt="녹화 중인 화면: 시간 00:04, 녹화 중 표시, 녹화되는 화면 미리보기, 일시정지·끝내기 버튼" style="max-width:420px"><figcaption>녹화하는 동안 시간과 미리보기가 보여요</figcaption></figure>
<figure><img src="/assets/dl/sr-ko-3.webp" width="532" height="155" loading="lazy" alt="저장한 영상 목록: 파일 이름, 날짜, 길이, 크기, 열기와 폴더에서 보기 버튼" style="max-width:420px"><figcaption>녹화가 끝나면 목록에서 바로 열거나 폴더에서 볼 수 있어요</figcaption></figure>
</section>
<section class="card"><h2 id="s2">쓰는 방법</h2>
<ol class="steps">
<li><b>설치하고 실행해요.</b> 아래 ‘처음 실행할 때 경고가 뜨면’을 참고하세요.</li>
<li><b>소리·마이크·해상도를 고르고 ‘녹화 시작’을 눌러요.</b> 내 목소리도 넣으려면 ‘마이크(내 목소리) 함께 녹음’을 켜요.</li>
<li><b>녹화할 대상을 골라요.</b> 전체 화면 또는 창 하나예요. 컴퓨터 소리까지 녹음하려면 선택 창 아래 <b>‘시스템 오디오 공유’</b>를 켜요.</li>
<li><b>3초 뒤 녹화가 시작되고 창이 내려가요.</b> 다 찍었으면 <b>Ctrl+Alt+R</b>을 누르거나 작업 표시줄에서 프로그램을 열어 ‘끝내기’를 눌러요. <b>Ctrl+Alt+P</b>는 일시정지예요.</li>
<li><b>영상은 동영상 폴더의 ‘HongLife Screen Recorder’ 폴더에 저장돼요.</b> 목록의 ‘열기’로 바로 재생할 수 있어요.</li>
</ol>
</section>
<section class="card"><h2 id="s3">처음 실행할 때 경고가 뜨면</h2>
<p>홍라이프 프로그램은 아직 유료 코드 서명 인증서가 없어서, 처음 실행할 때 운영체제가 “알 수 없는 앱”이라고 한 번 물어봐요. 파일은 이 페이지에 적힌 GitHub 주소에서만 받으세요.</p>
<ul>
<li><b>윈도우</b>: ‘Windows의 PC 보호’ 창이 뜨면 <b>추가 정보 → 실행</b>을 눌러요.</li>
<li><b>맥</b>: dmg를 열어 앱을 ‘응용 프로그램’ 폴더로 옮긴 뒤, 앱을 <b>오른쪽 클릭 → 열기 → 열기</b>를 눌러요. 처음 녹화할 때 ‘시스템 설정 → 개인정보 보호 및 보안 → 화면 및 시스템 오디오 녹음’에서 허용해야 해요.</li>
<li>받은 파일이 맞는지 확인하려면 위 표의 SHA-256 값과 비교해 보세요.</li>
</ul>
</section>
<section class="card"><h2 id="s4">설치하기 싫다면 웹으로도 돼요</h2>
<p>설치 없이 브라우저(크롬·엣지·사파리 PC)에서 바로 녹화하는 <a href="https://honglife.co.kr/convert/screen-record.html">웹 화면 녹화</a>도 있어요. 프로그램은 녹화하는 동안 영상을 1초마다 파일로 바로 저장해서, 긴 녹화도 메모리가 부족해지지 않는다는 점이 달라요.</p>
<p class="note">휴대폰은 기본 기능을 쓰세요. 아이폰은 제어 센터의 ‘화면 기록’, 안드로이드는 빠른 설정의 ‘화면 녹화’예요.</p>
</section>''',
    'faq': [
      ('화면 녹화 프로그램 정말 무료예요?', '네. 가격·광고·회원가입이 없고 녹화 시간 제한과 워터마크도 없어요.'),
      ('녹화한 영상은 어디에 저장돼요?', '윈도우는 ‘동영상(Videos)’ 폴더, 맥은 ‘동영상(Movies)’ 폴더 안의 ‘HongLife Screen Recorder’ 폴더예요. 프로그램의 ‘폴더 열기’를 누르면 바로 열려요.'),
      ('컴퓨터 소리(유튜브·게임 소리)도 녹음돼요?', '윈도우에서 ‘전체 화면’을 고르고 선택 창의 ‘시스템 오디오 공유’를 켜면 녹음돼요. 맥은 운영체제 제한으로 컴퓨터 소리가 녹음되지 않을 수 있어요.'),
      ('맥에서도 되나요?', '맥용(인텔·애플 칩 공용)도 있어요. 다만 지금 버전은 맥에서 충분히 시험하지 못했어요. 화면 선택 창이 뜨지 않으면 웹 화면 녹화를 써 주시고, 문의로 알려 주시면 고칠게요.'),
      ('바이러스 걱정은 없나요?', '설치 파일은 홍라이프 GitHub 저장소에서 자동으로 만들어져요. 다른 사이트에 올라온 파일은 받지 마시고, 받은 파일의 SHA-256 값이 이 페이지와 같은지 확인하면 더 안전해요.'),
    ],
  },
  'video-editor': {
    'name': '홍라이프 동영상 편집',
    'title': '동영상 편집 프로그램 무료 다운로드, 자르기·합치기',
    'desc': '윈도우·맥용 무료 동영상 편집 프로그램이에요. 자르기, 합치기, 용량 줄이기, 회전, 쇼츠 9:16 비율, MP3 추출, GIF 만들기를 워터마크 없이 할 수 있어요.',
    'h1': '<b>동영상 편집 프로그램</b> 무료 다운로드 (윈도우·맥)',
    'lead': '자주 하는 동영상 작업을 한 프로그램에 모았어요. 영상은 인터넷으로 올리지 않고 내 컴퓨터에서 바로 처리해서, 큰 파일도 빠르고 워터마크도 없어요.',
    'sum': ['<b>자르기</b>: 막대의 손잡이를 끌어 구간 고르기, 화질 그대로 몇 초 만에', '<b>합치기</b>: 여러 영상을 순서대로 이어 붙이기', '<b>용량 줄이기</b>: 해상도·화질 또는 목표 용량(MB)으로', '<b>회전·뒤집기</b>, <b>화면 비율</b>(쇼츠·릴스 9:16, 1:1, 4:5, 16:9)', '<b>MP3·M4A 추출</b>, 소리 없애기, <b>MP4·MOV·GIF·MP3</b>로 바꾸기', '워터마크·시간 제한·회원가입 없음, 영상을 인터넷으로 보내지 않음'],
    'body': '''
<section class="card"><h2 id="s1">이렇게 생겼어요</h2>
<figure><img src="/assets/dl/ve-ko-1.webp" width="816" height="517" loading="lazy" alt="홍라이프 동영상 편집 자르기 화면: 왼쪽 도구 목록, 가운데 영상 미리보기와 구간 손잡이가 있는 막대, 오른쪽 시작·끝 시간과 빠르게·정확하게 선택"><figcaption>자르기 · 막대의 파란 손잡이로 남길 구간을 골라요</figcaption></figure>
<figure><img src="/assets/dl/ve-ko-2.webp" width="816" height="517" loading="lazy" alt="화면 비율 화면: 9:16 쇼츠·릴스, 1:1, 4:5, 16:9 중 고르기와 흐린 배경·검은 여백·꽉 채우기 선택"><figcaption>화면 비율 · 가로 영상을 쇼츠용 세로 영상으로</figcaption></figure>
<figure><img src="/assets/dl/ve-ko-3.webp" width="816" height="517" loading="lazy" alt="용량 줄이기 화면: 해상도 480p, 화질 보통, 예상 크기, 저장 완료 후 열기와 폴더에서 보기 버튼"><figcaption>용량 줄이기 · 저장이 끝나면 바로 열거나 폴더에서 볼 수 있어요</figcaption></figure>
</section>
<section class="card"><h2 id="s2">쓰는 방법</h2>
<ol class="steps">
<li><b>동영상을 끌어다 놓거나 ‘파일 열기’</b>를 눌러요. MP4·MOV·MKV·AVI 등 대부분 열려요.</li>
<li><b>왼쪽에서 할 일을 골라요.</b> 자르기·합치기·용량 줄이기·회전·화면 비율·소리·형식 바꾸기예요.</li>
<li><b>오른쪽에서 설정하고 ‘저장하기’</b>를 눌러요. 진행률이 보이고 언제든 취소할 수 있어요.</li>
<li><b>새 파일은 원본과 같은 폴더</b>에 ‘이름_cut.mp4’처럼 저장돼요. 원본은 바뀌지 않아요.</li>
</ol>
<p class="note">단축키: 스페이스바 재생·멈춤, ←/→ 한 프레임(Shift 누르면 5초), 자르기에서 I 시작·O 끝.</p>
</section>
<section class="card"><h2 id="s3">처음 실행할 때 경고가 뜨면</h2>
<ul>
<li><b>윈도우</b>: ‘Windows의 PC 보호’ 창이 뜨면 <b>추가 정보 → 실행</b>을 눌러요.</li>
<li><b>맥</b>: 앱을 ‘응용 프로그램’ 폴더로 옮긴 뒤 <b>오른쪽 클릭 → 열기 → 열기</b>를 눌러요.</li>
<li>받은 파일이 맞는지 확인하려면 위 표의 SHA-256 값과 비교해 보세요.</li>
</ul>
<p class="note">홍라이프 프로그램은 아직 유료 코드 서명 인증서가 없어서 이런 확인이 한 번 떠요. 이 프로그램은 동영상 처리에 공개 소프트웨어 FFmpeg(LGPL 2.1)를 함께 담았어요. FFmpeg 소스는 ffmpeg.org에서 받을 수 있어요.</p>
</section>''',
    'faq': [
      ('동영상 편집 프로그램 정말 무료예요?', '네. 가격·광고·회원가입이 없고 저장한 영상에 워터마크도 붙지 않아요.'),
      ('화질 손실 없이 자를 수 있나요?', '자르기에서 ‘빠르게’를 고르면 다시 인코딩하지 않아 화질 그대로 몇 초 만에 잘라요. 다만 시작점이 가까운 키프레임으로 조금 앞당겨질 수 있어서, 프레임 단위로 정확히 자르려면 ‘정확하게’를 고르세요.'),
      ('카톡으로 보낼 수 있게 용량을 줄이려면?', '‘용량 줄이기’에서 720p나 480p를 고르거나, 목표 용량에 원하는 MB를 적으면 그 크기에 맞춰 화질을 정해요.'),
      ('가로 영상을 쇼츠·릴스용 세로로 바꿀 수 있나요?', '‘화면 비율’에서 9:16을 고르면 돼요. 남는 위아래는 흐린 배경, 검은 여백, 꽉 채우기(가장자리 잘림) 중에서 고를 수 있어요.'),
      ('영상이 인터넷으로 올라가나요?', '아니요. 모든 처리는 내 컴퓨터 안에서 해요.'),
    ],
  },
  'voice-recorder': {
    'name': '홍라이프 녹음기',
    'title': '녹음 프로그램 무료 다운로드, 마커·단축키까지',
    'desc': '윈도우·맥용 무료 녹음 프로그램이에요. M4A·WAV로 녹음하고, 소리 모양을 보며 마커를 찍고, 창을 내려도 단축키로 녹음해요. 설치 파일 1.2MB.',
    'h1': '<b>녹음 프로그램</b> 무료 다운로드 (윈도우·맥)',
    'lead': '강의·회의·인터뷰·노래 연습을 녹음하는 무료 프로그램이에요. 녹음하는 동안 바로 파일에 저장돼서 몇 시간을 녹음해도 메모리 걱정이 없고, 녹음은 인터넷으로 보내지 않아요.',
    'sum': ['<b>M4A</b>(작은 파일, 휴대폰에서도 재생)·<b>WAV</b>(무손실 원음) 녹음', '실시간 <b>소리 모양</b>과 음량 미터, 너무 큰 소리 경고', '중요한 순간에 <b>마커</b> 찍기 (시각 목록을 함께 저장)', '창을 내려도 쓰는 단축키 <b>Ctrl+Alt+R</b> 녹음·끝내기, <b>Ctrl+Alt+P</b> 일시정지, <b>Ctrl+Alt+M</b> 마커', '<b>잡음 줄이기</b>·메아리 줄이기·자동 음량, 마이크 고르기', '녹음 목록에서 바로 재생, 시간 제한·회원가입 없음'],
    'body': '''
<section class="card"><h2 id="s1">이렇게 생겼어요</h2>
<figure><img src="/assets/dl/vr-ko-2.webp" width="560" height="900" loading="lazy" alt="홍라이프 녹음기 녹음 중 화면: 시간 00:08.2, 소리 모양 막대, 음량 미터, 마커·일시정지·끝내기 버튼, 마커 00:03과 00:05" style="max-width:360px"><figcaption>녹음 중 · 소리 모양을 보면서 마커를 찍어요 (빨간 줄이 마커)</figcaption></figure>
<figure><img src="/assets/dl/vr-ko-3.webp" width="560" height="900" loading="lazy" alt="녹음 설정 화면: 마이크 선택, M4A·WAV 형식, 96k·128k·192k 음질, 모노·스테레오, 잡음 줄이기·메아리 줄이기·자동 음량 스위치" style="max-width:360px"><figcaption>녹음 설정 · 형식·음질·잡음 줄이기를 골라요</figcaption></figure>
</section>
<section class="card"><h2 id="s2">쓰는 방법</h2>
<ol class="steps">
<li><b>설치하고 실행한 뒤 빨간 버튼</b>을 눌러요. 처음에 마이크 사용을 허락해 주세요.</li>
<li><b>중요한 부분에서 ‘마커’</b>를 눌러요. 나중에 그 시각으로 바로 찾아갈 수 있어요.</li>
<li><b>가운데 버튼은 일시정지</b>, 오른쪽 ‘끝내기’를 누르면 저장돼요. 창을 내렸다면 <b>Ctrl+Alt+R</b>로 끝내요.</li>
<li><b>녹음은 음악 폴더의 ‘HongLife Recorder’</b>에 저장되고, 목록에서 바로 들을 수 있어요.</li>
</ol>
<p class="note">마커는 녹음 파일 옆에 ‘파일이름.markers.txt’로 함께 저장돼요.</p>
</section>
<section class="card"><h2 id="s3">처음 실행할 때 경고가 뜨면</h2>
<ul>
<li><b>윈도우</b>: ‘Windows의 PC 보호’ 창이 뜨면 <b>추가 정보 → 실행</b>을 눌러요.</li>
<li><b>맥</b>: 앱을 ‘응용 프로그램’ 폴더로 옮긴 뒤 <b>오른쪽 클릭 → 열기 → 열기</b>를 눌러요. 처음 녹음할 때 마이크 사용을 허용해 주세요.</li>
<li>받은 파일이 맞는지 확인하려면 위 표의 SHA-256 값과 비교해 보세요.</li>
</ul>
<p class="note">홍라이프 프로그램은 아직 유료 코드 서명 인증서가 없어서 이런 확인이 한 번 떠요. MP3가 필요하면 <a href="video-editor.html">홍라이프 동영상 편집</a>의 ‘형식 바꾸기 → MP3’로 바꿀 수 있어요.</p>
</section>''',
    'faq': [
      ('녹음 프로그램 정말 무료예요?', '네. 가격·광고·회원가입이 없고 녹음 시간 제한도 없어요.'),
      ('M4A와 WAV 중 무엇을 고를까요?', '말소리·강의는 M4A가 좋아요. 1분에 약 1MB로 작고 휴대폰에서도 재생돼요. 음악이나 편집할 원음이 필요하면 WAV를 고르세요. 1분에 약 5~10MB예요.'),
      ('창을 내려도 녹음이 되나요?', '네. 창을 내려도 계속 녹음되고, Ctrl+Alt+R(녹음·끝내기), Ctrl+Alt+P(일시정지), Ctrl+Alt+M(마커) 단축키가 어디서나 작동해요.'),
      ('MP3로 저장할 수 있나요?', '지금 버전은 M4A·WAV로 저장해요. MP3가 필요하면 홍라이프 동영상 편집의 형식 바꾸기로 MP3로 바꿀 수 있어요.'),
      ('녹음이 인터넷으로 올라가나요?', '아니요. 녹음은 내 컴퓨터에만 저장돼요.'),
    ],
  },
  'calendar': {
    'name': '홍라이프 달력',
    'title': '달력 프로그램 무료 다운로드, 일정·메모·공휴일',
    'desc': '윈도우·맥·안드로이드용 무료 달력 프로그램이에요. 일정·반복 일정·D-day·알림, 날짜별 메모, 나라별 공휴일. 자료는 내 기기에만 저장돼요.',
    'h1': '<b>달력 프로그램</b> 무료 다운로드 (윈도우·맥·안드로이드)',
    'lead': '일정을 적고 날짜마다 메모를 남기는 무료 달력 프로그램이에요. 한국·미국 공휴일이 표시되고, 자료는 인터넷으로 보내지 않고 내 기기에만 저장돼요.',
    'sum': ['월 보기·목록 보기, 일정 추가·고치기·지우기', '여러 날 일정, 시간, <b>반복</b>(매일·매주·매월·매년), 색 6가지', '<b>D-day</b>를 맨 위에 표시, 일정 <b>알림</b>(정시·10분·1시간·하루 전)', '<b>날짜별 메모</b> 자동 저장, 일정·메모 찾기', '나라별 공휴일(한국·미국), 한국어·영어', '백업(.json)·캘린더 파일(.ics) 저장·불러오기'],
    'body': '''
<section class="card"><h2 id="s1">이렇게 생겼어요</h2>
<figure><img src="/assets/dl/cal-ko-1.webp" width="816" height="564" loading="lazy" alt="홍라이프 달력 프로그램 화면: 2026년 12월 달력, 25일 기독탄신일 표시, 오른쪽에 선택한 날의 일정과 노트 칸"><figcaption>월 보기 · 오른쪽에서 그날 일정과 메모를 바로 적어요</figcaption></figure>
</section>
<section class="card"><h2 id="s2">쓰는 방법</h2>
<ol class="steps">
<li><b>설치하고 실행해요.</b> 처음 실행할 때 경고가 뜨면 아래를 참고하세요.</li>
<li><b>날짜를 누르고 ‘이 날 일정 추가’</b>를 눌러 제목·시간·반복·알림을 정해요.</li>
<li><b>오른쪽 ‘노트’ 칸</b>에 적은 메모는 자동으로 저장돼요.</li>
<li><b>설정</b>에서 나라(공휴일)·언어·주 시작 요일을 바꾸고, 백업 파일을 저장해 둬요.</li>
</ol>
</section>
<section class="card"><h2 id="s3">처음 실행할 때 경고가 뜨면</h2>
<ul>
<li><b>윈도우</b>: ‘Windows의 PC 보호’ 창이 뜨면 <b>추가 정보 → 실행</b>을 눌러요.</li>
<li><b>맥</b>: 앱을 ‘응용 프로그램’ 폴더로 옮긴 뒤 <b>오른쪽 클릭 → 열기 → 열기</b>를 눌러요.</li>
<li><b>안드로이드</b>: APK를 열면 ‘출처를 알 수 없는 앱 설치’ 허용을 물어봐요. 지금 버전은 시험용 서명이라, 새 버전이 나오면 지우고 다시 설치해야 할 수 있어요.</li>
</ul>
<p class="note">홍라이프 프로그램은 아직 유료 코드 서명 인증서가 없어서 이런 확인이 한 번 떠요. 파일은 이 페이지의 GitHub 주소에서만 받으세요.</p>
</section>''',
    'faq': [
      ('달력 프로그램 무료예요?', '네. 가격·광고·회원가입이 없어요.'),
      ('일정이 인터넷에 올라가나요?', '아니요. 일정과 메모는 이 기기에만 저장돼요. 다른 기기로 옮기려면 설정에서 백업(.json)을 저장해 불러오세요.'),
      ('구글 캘린더로 옮길 수 있나요?', '설정에서 캘린더 파일(.ics)로 저장한 뒤 구글 캘린더의 ‘가져오기’로 넣을 수 있어요.'),
      ('알림은 프로그램을 꺼도 오나요?', '지금 버전은 프로그램이 켜져 있을 때만 알림이 와요.'),
    ],
  },
 },
 'en': {
  'site': 'Hong Life Calculators', 'home': '/en/', 'hub': 'Free programs', 'lang': 'en', 'loc': 'en_US',
  'osname': {'win': 'Windows', 'winmsi': 'Windows (MSI, for IT deployment)', 'mac': 'Mac (Intel & Apple silicon)', 'android': 'Android (APK)'},
  'btn': {'win': 'Download for Windows', 'mac': 'Download for Mac', 'android': 'Download for Android'},
  'files': 'All installer files', 'size': 'Size', 'ver': 'Version', 'sha': 'Checksum (SHA-256)', 'free': 'Free · No ads · No sign-up',
  'other': 'More free programs', 'released': 'Released', 'filecol': 'File · Checksum (SHA-256)',
  'foot': '<div><a href="/en/">All calculators</a> · <a href="/en/download/">Free programs</a> · <a href="/about.html">About</a> · <a href="/privacy.html">Privacy</a></div>'
          '<div>Installers download directly from the Hong Life repository on GitHub.</div>',
  'index': {
    'title': 'Free Programs for Windows, Mac & Android | Hong Life',
    'desc': 'Free programs from Hong Life: screen recorder, video editor and voice recorder for Windows and Mac, plus a calendar app. No ads, no sign-up.',
    'h1': '<b>Free programs</b> to download',
    'lead': 'Besides our web calculators and tools, we make a few small programs you can install. They are free, with no ads and no sign-up, and your data stays on your own device.',
  },
  'screen-recorder': {
    'name': 'Hong Life Screen Recorder',
    'title': 'Free Screen Recorder for Windows & Mac, No Watermark',
    'desc': 'A free screen recorder for Windows and Mac. Record your full screen or a window with system sound and mic. No time limit, no watermark. 1.2 MB installer.',
    'h1': '<b>Free screen recorder</b> for Windows and Mac',
    'lead': 'Record lessons, meetings, games or how-to videos. There is no time limit and no watermark, and videos save straight to your Videos folder. Nothing is uploaded.',
    'sum': ['Record your full screen or one window', 'Capture <b>system sound</b> and your <b>microphone</b> together (pick any mic)', '<b>No time limit, no watermark</b>; pause and resume', 'The window hides while recording; press <b>Ctrl+Alt+R</b> to stop', 'Saves as MP4 (WEBM on computers without MP4 support)', '<b>1.2 MB</b> installer; videos never leave your computer'],
    'body': '''
<section class="card"><h2 id="s1">What it looks like</h2>
<figure><img src="/assets/dl/sr-en-1.webp" width="560" height="900" loading="lazy" alt="Hong Life Screen Recorder main window with Start recording, Pause and Stop buttons, sound and microphone options, resolution, frame rate, file format and save folder" style="max-width:360px"><figcaption>The main window: options and save folder on one screen</figcaption></figure>
<figure><img src="/assets/dl/sr-en-2.webp" width="532" height="453" loading="lazy" alt="Recording in progress: timer at 00:04, Recording label, a live preview of the screen, and Pause and Stop buttons" style="max-width:420px"><figcaption>While recording you see the timer and a live preview</figcaption></figure>
<figure><img src="/assets/dl/sr-en-3.webp" width="532" height="146" loading="lazy" alt="Saved recordings list with file name, date, length, size, and Open and Show in folder buttons" style="max-width:420px"><figcaption>Open a recording or show it in its folder right from the list</figcaption></figure>
</section>
<section class="card"><h2 id="s2">How to record your screen</h2>
<ol class="steps">
<li><b>Install and open the app.</b> See “If you see a warning” below.</li>
<li><b>Pick sound, mic and resolution, then click Start recording.</b> Turn on “Record microphone” to add your voice.</li>
<li><b>Choose what to record:</b> the entire screen or one window. To capture computer sound, turn on <b>“Share system audio”</b> in the picker.</li>
<li><b>Recording starts after 3 seconds and the window hides.</b> Press <b>Ctrl+Alt+R</b> to stop, or open the app from the taskbar and click Stop. <b>Ctrl+Alt+P</b> pauses.</li>
<li><b>Your video is in Videos › HongLife Screen Recorder.</b> Click Open in the list to play it.</li>
</ol>
</section>
<section class="card"><h2 id="s3">If you see a warning the first time</h2>
<p>Our programs don't have a paid code-signing certificate yet, so your computer asks once before opening an “unknown” app. Only download the files from the GitHub links on this page.</p>
<ul>
<li><b>Windows</b>: if “Windows protected your PC” appears, click <b>More info → Run anyway</b>.</li>
<li><b>Mac</b>: open the .dmg, drag the app to Applications, then <b>right-click the app → Open → Open</b>. The first time you record, allow it in <b>System Settings → Privacy &amp; Security → Screen &amp; System Audio Recording</b>.</li>
<li>To check your download, compare its SHA-256 checksum with the table above.</li>
</ul>
</section>
<section class="card"><h2 id="s4">Rather not install anything?</h2>
<p>Use our <a href="https://honglife.co.kr/convert/screen-record.html">web screen recorder</a> (Korean page) in Chrome, Edge or Safari on a computer. The program is different in one way: it writes the video to a file every second while you record, so long recordings don't run out of memory.</p>
<p class="note">On phones, use the built-in tools: Screen Recording in Control Center on iPhone, or Screen record in Quick Settings on Android.</p>
</section>''',
    'faq': [
      ('Is this screen recorder really free?', 'Yes. No price, no ads, no sign-up, no time limit and no watermark.'),
      ('Where are my recordings saved?', 'In your Videos folder (Movies on a Mac), inside “HongLife Screen Recorder”. Click Open folder in the app to go there.'),
      ('Can it record computer sound, like YouTube or games?', 'On Windows, choose Entire screen and turn on “Share system audio” in the picker. On a Mac, system sound may not be captured because of macOS limits.'),
      ('Does it work on Mac?', 'There is a Mac version for Intel and Apple silicon, but this first version hasn\'t been widely tested on Mac yet. If the screen picker doesn\'t appear, use the web recorder and let us know so we can fix it.'),
      ('Is it safe to install?', 'The installers are built automatically from the Hong Life repository on GitHub. Don\'t download them from other sites, and compare the SHA-256 checksum with this page if you want to be sure.'),
    ],
  },
  'video-editor': {
    'name': 'Hong Life Video Editor',
    'title': 'Free Video Editor for Windows & Mac: Trim, Merge',
    'desc': 'A free video editor for Windows and Mac. Trim, merge, compress, rotate, make 9:16 Shorts, extract MP3 and make GIFs, with no watermark and nothing uploaded.',
    'h1': '<b>Free video editor</b> for Windows and Mac',
    'lead': 'The video jobs people do most, in one small program. Everything runs on your own computer, so big files are fast, nothing is uploaded, and there is no watermark.',
    'sum': ['<b>Trim</b>: drag handles on the timeline; lossless in seconds', '<b>Merge</b> several clips in order', '<b>Compress</b> by resolution and quality, or to a target size in MB', '<b>Rotate & flip</b>, <b>aspect ratio</b> (9:16 Shorts and Reels, 1:1, 4:5, 16:9)', '<b>Extract MP3 or M4A</b>, mute, convert to <b>MP4, MOV, GIF or MP3</b>', 'No watermark, no time limit, no sign-up, no uploading'],
    'body': '''
<section class="card"><h2 id="s1">What it looks like</h2>
<figure><img src="/assets/dl/ve-en-1.webp" width="816" height="517" loading="lazy" alt="Hong Life Video Editor trim screen: tool list on the left, video preview with a timeline and range handles in the middle, start and end times with Fast or Exact on the right"><figcaption>Trim: drag the blue handles to choose the part to keep</figcaption></figure>
<figure><img src="/assets/dl/ve-en-2.webp" width="816" height="517" loading="lazy" alt="Aspect ratio screen with 9:16 Shorts and Reels, 1:1, 4:5 and 16:9 options, and blurred video, black bars or fill frame for the extra space"><figcaption>Aspect ratio: turn a wide video into a vertical Short</figcaption></figure>
<figure><img src="/assets/dl/ve-en-3.webp" width="816" height="517" loading="lazy" alt="Compress screen with 480p resolution, Normal quality, estimated size, and a saved file card with Open and Show in folder buttons"><figcaption>Compress: open the result or show it in its folder when it's done</figcaption></figure>
</section>
<section class="card"><h2 id="s2">How to use it</h2>
<ol class="steps">
<li><b>Drop a video on the window or click Open file.</b> MP4, MOV, MKV, AVI and most other formats open.</li>
<li><b>Pick a tool on the left:</b> trim, merge, compress, rotate, aspect ratio, audio or convert.</li>
<li><b>Choose your settings on the right and click Save.</b> You can watch the progress and cancel any time.</li>
<li><b>The new file is saved next to the original</b> with a name like “name_cut.mp4”. Your original is never changed.</li>
</ol>
<p class="note">Shortcuts: Space to play or pause, ←/→ to step one frame (hold Shift for 5 seconds), and I / O to set the trim start and end.</p>
</section>
<section class="card"><h2 id="s3">If you see a warning the first time</h2>
<ul>
<li><b>Windows</b>: if “Windows protected your PC” appears, click <b>More info → Run anyway</b>.</li>
<li><b>Mac</b>: drag the app to Applications, then <b>right-click → Open → Open</b>.</li>
<li>To check your download, compare its SHA-256 checksum with the table above.</li>
</ul>
<p class="note">Our programs don't have a paid code-signing certificate yet, which is why this check appears once. This program includes the open-source FFmpeg (LGPL 2.1) for video processing. FFmpeg source code is available at ffmpeg.org.</p>
</section>''',
    'faq': [
      ('Is this video editor really free?', 'Yes. No price, no ads, no sign-up, and no watermark on your videos.'),
      ('Can I trim without losing quality?', 'Choose Fast in Trim. It cuts without re-encoding, so quality stays the same and it takes seconds. The start may move slightly earlier to the nearest keyframe; choose Exact for frame-accurate cuts.'),
      ('How do I make a video small enough to email or text?', 'In Compress, pick 720p or 480p, or type a target size in MB and the program sets the quality to fit.'),
      ('Can I turn a wide video into a vertical Short or Reel?', 'Yes. Choose 9:16 in Aspect ratio, then fill the extra space with a blurred copy of the video, black bars, or fill the frame by cropping the edges.'),
      ('Are my videos uploaded anywhere?', 'No. Everything is processed on your own computer.'),
    ],
  },
  'voice-recorder': {
    'name': 'Hong Life Voice Recorder',
    'title': 'Free Voice Recorder for Windows & Mac (M4A, WAV)',
    'desc': 'A free voice recorder for Windows and Mac. Record M4A or WAV, watch the live waveform, drop markers, and use hotkeys even with the window minimized. 1.2 MB.',
    'h1': '<b>Free voice recorder</b> for Windows and Mac',
    'lead': 'Record lectures, meetings, interviews or music practice. Audio is written to disk as you record, so hours-long sessions never run out of memory, and nothing is uploaded.',
    'sum': ['Record <b>M4A</b> (small, plays on phones) or <b>WAV</b> (lossless)', 'Live <b>waveform</b> and level meter with a too-loud warning', 'Drop <b>markers</b> at key moments (saved as a time list)', 'Global hotkeys even when minimized: <b>Ctrl+Alt+R</b> record/stop, <b>Ctrl+Alt+P</b> pause, <b>Ctrl+Alt+M</b> marker', '<b>Noise reduction</b>, echo reduction, auto volume, mic picker', 'Play recordings right from the list; no time limit, no sign-up'],
    'body': '''
<section class="card"><h2 id="s1">What it looks like</h2>
<figure><img src="/assets/dl/vr-en-2.webp" width="560" height="900" loading="lazy" alt="Hong Life Voice Recorder while recording: timer 00:08.2, waveform bars, level meter, Marker, Pause and Stop buttons, markers at 00:03 and 00:05" style="max-width:360px"><figcaption>Recording: watch the waveform and drop markers (the red bar is a marker)</figcaption></figure>
<figure><img src="/assets/dl/vr-en-3.webp" width="560" height="900" loading="lazy" alt="Recording settings: microphone picker, M4A or WAV format, 96k, 128k or 192k quality, mono or stereo, and switches for noise reduction, echo reduction and auto volume" style="max-width:360px"><figcaption>Settings: format, quality and noise reduction</figcaption></figure>
</section>
<section class="card"><h2 id="s2">How to use it</h2>
<ol class="steps">
<li><b>Install, open the app and press the red button.</b> Allow microphone access the first time.</li>
<li><b>Press Marker at important moments</b> so you can find them later.</li>
<li><b>The middle button pauses</b>; Stop saves the file. If the window is minimized, press <b>Ctrl+Alt+R</b>.</li>
<li><b>Recordings go to Music › HongLife Recorder</b> and you can play them from the list.</li>
</ol>
<p class="note">Markers are saved next to the recording as “filename.markers.txt”.</p>
</section>
<section class="card"><h2 id="s3">If you see a warning the first time</h2>
<ul>
<li><b>Windows</b>: if “Windows protected your PC” appears, click <b>More info → Run anyway</b>.</li>
<li><b>Mac</b>: drag the app to Applications, then <b>right-click → Open → Open</b>. Allow the microphone the first time you record.</li>
<li>To check your download, compare its SHA-256 checksum with the table above.</li>
</ul>
<p class="note">Our programs don't have a paid code-signing certificate yet, which is why this check appears once. Need MP3? Convert with <a href="video-editor.html">Hong Life Video Editor</a> → Convert → MP3.</p>
</section>''',
    'faq': [
      ('Is this voice recorder really free?', 'Yes. No price, no ads, no sign-up and no time limit.'),
      ('Should I pick M4A or WAV?', 'M4A is best for voice and lectures: about 1 MB per minute and it plays on phones. Pick WAV for music or audio you will edit; it is about 5 to 10 MB per minute.'),
      ('Does it keep recording when minimized?', 'Yes. It keeps recording, and the hotkeys Ctrl+Alt+R (record/stop), Ctrl+Alt+P (pause) and Ctrl+Alt+M (marker) work from any app.'),
      ('Can it save MP3?', 'This version saves M4A or WAV. For MP3, convert the file with Hong Life Video Editor.'),
      ('Are my recordings uploaded?', 'No. Recordings are saved only on your computer.'),
    ],
  },
  'calendar': {
    'name': 'Hong Life Calendar',
    'title': 'Free Calendar App for Windows, Mac & Android',
    'desc': 'A free calendar app for Windows, Mac and Android: events, repeats, countdowns, reminders, daily notes and public holidays. Your data stays on your device.',
    'h1': '<b>Free calendar app</b> for Windows, Mac and Android',
    'lead': 'Plan events and keep a note for every day. US and Korean public holidays are built in, and everything stays on your own device. Nothing is uploaded.',
    'sum': ['Month and list views; add, edit and delete events', 'Multi-day events, times, <b>repeats</b> (daily, weekly, monthly, yearly), 6 colors', '<b>Countdowns</b> pinned at the top and <b>reminders</b> (on time, 10 min, 1 hour, 1 day before)', '<b>Daily notes</b> that save automatically; search events and notes', 'Public holidays (US and Korea); English and Korean', 'Back up to .json and export or import .ics calendar files'],
    'body': '''
<section class="card"><h2 id="s1">What it looks like</h2>
<figure><img src="/assets/dl/cal-en-1.webp" width="816" height="564" loading="lazy" alt="Hong Life Calendar month view for December 2026 with Christmas Day marked, and a side panel for the selected day's events and note"><figcaption>Month view with a side panel for the day's events and note</figcaption></figure>
</section>
<section class="card"><h2 id="s2">How to use it</h2>
<ol class="steps">
<li><b>Install and open the app.</b> See below if you get a warning.</li>
<li><b>Click a day, then “Add event on this day”</b> to set the title, time, repeat and reminder.</li>
<li><b>Type in the Note box</b> on the right. It saves automatically.</li>
<li><b>Open Settings</b> to change the country for holidays, language and first day of the week, and to save a backup.</li>
</ol>
</section>
<section class="card"><h2 id="s3">If you see a warning the first time</h2>
<ul>
<li><b>Windows</b>: if “Windows protected your PC” appears, click <b>More info → Run anyway</b>.</li>
<li><b>Mac</b>: drag the app to Applications, then <b>right-click → Open → Open</b>.</li>
<li><b>Android</b>: opening the APK asks you to allow installs from unknown sources. This version uses a test signature, so you may need to uninstall it before installing a newer version.</li>
</ul>
<p class="note">Our programs don't have a paid code-signing certificate yet, which is why this check appears once. Only download from the GitHub links on this page.</p>
</section>''',
    'faq': [
      ('Is the calendar app free?', 'Yes. No price, no ads and no sign-up.'),
      ('Are my events uploaded anywhere?', 'No. Events and notes stay on this device. To move them, save a .json backup in Settings and import it on the other device.'),
      ('Can I move events to Google Calendar?', 'Yes. Export an .ics file in Settings, then use Import in Google Calendar.'),
      ('Do reminders work when the app is closed?', 'Not yet. In this version reminders appear while the app is open.'),
    ],
  },
 },
}

CSS = ('<style id="dl-css">'
       '.dl-main .dl-btns{display:flex;flex-wrap:wrap;gap:8px}.dl-main .dl-btns .btn{flex:1 1 220px}.dl-main .dl-btns .btn.big{flex-basis:100%}'
       '.dl-free{font-size:13.5px;font-weight:700;color:#7A5714;margin:0 0 12px}'
       'figure{margin:12px 0 16px;text-align:center}figure img{display:block;width:100%;height:auto;margin:0 auto;border-radius:12px;border:1px solid var(--line)}'
       'figcaption{font-size:13.5px;color:var(--muted);margin-top:6px}'
       '.dl-tbl td{white-space:normal!important}.dl-tbl code{font-size:11.5px;word-break:break-all;overflow-wrap:anywhere;color:var(--muted)}'
       '.apps{display:grid;gap:12px;margin-bottom:10px}.apps a.app{display:flex;gap:14px;align-items:center;border:1.5px solid var(--line);border-radius:14px;padding:14px;text-decoration:none;color:var(--head)}'
       '.apps a.app:hover{border-color:var(--gold)}.apps .ic{width:56px;height:56px;flex:none;border-radius:14px;display:grid;place-items:center}'
       '.apps b{display:block;font-size:17px}.apps span.t{display:block;font-size:14px;color:var(--muted);font-weight:500;line-height:1.5}'
       '</style>')

ICON = {
    'screen-recorder': '<span class="ic" style="background:#1D2230" aria-hidden="true"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M9 20h6M12 16v4"/><circle cx="12" cy="10" r="2.6" fill="#E5484D" stroke="none"/></svg></span>',
    'video-editor': '<span class="ic" style="background:#1D2230" aria-hidden="true"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M10 8v4.5l3.8-2.2z" fill="#8F88FF" stroke="none"/><path d="M4 20h16"/><path d="M8 18.5v3M16 18.5v3" stroke="#8F88FF"/></svg></span>',
    'voice-recorder': '<span class="ic" style="background:#1D2230" aria-hidden="true"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/><path d="M2.5 10v3M21.5 10v3" stroke="#8F88FF"/></svg></span>',
    'calendar': '<span class="ic" style="background:#F4EEDF" aria-hidden="true"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#8A6414" stroke-width="2" stroke-linecap="round"><rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg></span>',
}


def page(lang, slug, title, desc, h1, lead, crumbs, body, ld, tpl_head):
    t = T[lang]
    tail = '' if slug == 'index' else slug + '.html'
    url = f'{B}/{lang}/download/{tail}'
    other = 'en' if lang == 'ko' else 'ko'
    opath = f'/{other}/download/{tail}'
    h = tpl_head
    h = re.sub(r'<html lang="[^"]*"', f'<html lang="{t["lang"]}"', h, count=1)
    h = re.sub(r'<title>.*?</title>', f'<title>{esc(title)}</title>', h, count=1, flags=re.S)
    h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + esc(desc), h, count=1)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, h, count=1)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + esc(title), h, count=1)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + esc(desc), h, count=1)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, h, count=1)
    h = re.sub(r'(<meta property="og:locale" content=")[^"]*', lambda m: m.group(1) + t['loc'], h, count=1)
    h = re.sub(r'(<meta property="og:site_name" content=")[^"]*', lambda m: m.group(1) + esc(t['site']), h, count=1)
    h = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + esc(title), h, count=1)
    alt = (f'<link rel="alternate" hreflang="{t["lang"]}" href="{url}">'
           f'<link rel="alternate" hreflang="{T[other]["lang"]}" href="{B + opath}">'
           f'<link rel="alternate" hreflang="x-default" href="{B}/en/download/{tail}">')
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    h = h.replace('<link rel="canonical"', alt + '<link rel="canonical"', 1) + lds + CSS + '</head>'
    brand = (f'<div class="brandbar"><div class="in"><a class="logo" href="{t["home"]}"><img class="hl-mark" src="/assets/brand/symbol-small.svg" width="28" height="28" alt="">{esc(t["site"])}</a>'
             '</div></div>')
    cr = '<nav class="crumb" aria-label="Breadcrumb">' + ' › '.join(f'<a href="{u}">{esc(n)}</a>' if u else f'<span>{esc(n)}</span>' for n, u in crumbs) + '</nav>'
    out = (h + '<body>' + brand + '<div class="wrap">' + cr
           + f'<header class="top"><p class="kicker">{esc(t["hub"])} · {esc(t["site"])} · <a href="{opath}" hreflang="{other}" style="color:inherit">{"English" if lang == "ko" else "한국어"}</a></p><h1>{h1}</h1><p class="lead">{lead}</p></header>'
           + body + f'<footer class="site">{t["foot"]}</footer></div></body></html>')
    d = os.path.join(root, lang, 'download')
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html' if slug == 'index' else slug + '.html'), 'w', encoding='utf-8').write(out)
    return url


def dl_box(lang, slug):
    t, a = T[lang], APPS[slug]
    f = {k: (n, s) for k, n, s, _ in a['files']}
    prim = [k for k in ('win', 'mac', 'android') if k in f]
    btns = ''.join(f'<a class="btn {"big" if i == 0 else "ghost"}" data-os="{k}" href="{REL}{a["tag"]}/{f[k][0]}" rel="nofollow">'
                   f'{esc(t["btn"][k])} · {mb(f[k][1])}</a>' for i, k in enumerate(prim))
    rows = ''.join(f'<tr><td><b>{esc(t["osname"][k])}</b><br><a href="{REL}{a["tag"]}/{n}" rel="nofollow">{esc(n)}</a><br><code>{h}</code></td><td class="r">{mb(s)}</td></tr>'
                   for k, n, s, h in a['files'])
    s_items = ''.join(f'<li>{x}</li>' for x in t[slug]['sum'])
    sumh = '한눈에 보기' if lang == 'ko' else 'At a glance'
    js = ('<script>(function(){var u=navigator.userAgent||"",p=(navigator.userAgentData&&navigator.userAgentData.platform)||navigator.platform||"",'
          'os=/Android/i.test(u)?"android":(/Mac/i.test(p)&&!(navigator.maxTouchPoints>1)?"mac":(/Win/i.test(p)?"win":""));'
          'var box=document.querySelector(".dl-main .dl-btns");if(!os||!box)return;var b=box.querySelector("[data-os="+os+"]");if(!b)return;'
          'box.querySelectorAll(".btn").forEach(function(x){x.classList.remove("big");x.classList.add("ghost")});b.classList.remove("ghost");b.classList.add("big");box.insertBefore(b,box.firstChild)})();</script>')
    return (f'<section class="card cta dl-main"><div class="sum"><h2>{sumh}</h2><ul>{s_items}</ul></div>'
            f'<p class="dl-free">{esc(t["free"])} · {esc(t["ver"])} {a["ver"]} · {esc(t["released"])} {a["date"]}</p>'
            f'<div class="dl-btns">{btns}</div>{js}</section>'
            f'<section class="card"><h2 id="files">{esc(t["files"])}</h2><div class="scroll"><table class="dl-tbl"><tr><th>{esc(t["filecol"])}</th><th class="r">{esc(t["size"])}</th></tr>{rows}</table></div></section>')


def app_card(lang, s, full):
    t, a = T[lang], APPS[s]
    oses = ' · '.join(esc(t['osname'][k].split(' (')[0]) for k, *_ in a['files'] if k != 'winmsi')
    d = t[s]['desc'] if full else re.split(r'(?<=\.)\s', t[s]['desc'])[0]
    return f'<a class="app" href="{s}.html">{ICON[s]}<span><b>{esc(t[s]["name"])}</b><span class="t">{esc(d)}<br>{oses} · v{a["ver"]}</span></span></a>'


def main():
    if not os.path.isfile(TPL):
        print('downloads: template missing, skipped'); return
    tpl = open(TPL, encoding='utf-8').read()
    head = tpl.split('</head>', 1)[0]
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)
    head = re.sub(r'<link rel="alternate"[^>]*hreflang[^>]*>\s*', '', head)
    head = re.sub(r'<meta name="(robots|googlebot)"[^>]*>', '', head)
    urls = []
    for lang in ('ko', 'en'):
        t = T[lang]
        hub = (t['hub'], f'/{lang}/download/')
        home = ('홈' if lang == 'ko' else 'Home', t['home'])
        for slug, a in APPS.items():
            c = t[slug]
            faqh = '자주 묻는 질문' if lang == 'ko' else 'FAQ'
            fh = f'<section class="card faq" id="faq"><h2>{faqh}</h2>' + ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(x)}</p></details>' for q, x in c['faq']) + '</section>'
            oh = f'<section class="card"><h2>{esc(t["other"])}</h2><div class="apps">' + ''.join(app_card(lang, s2, False) for s2 in APPS if s2 != slug) + '</div></section>'
            url = f'{B}/{lang}/download/{slug}.html'
            ld = [{'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': c['name'], 'operatingSystem': a['os'],
                   'applicationCategory': a['cat'], 'softwareVersion': a['ver'], 'datePublished': a['date'], 'url': url,
                   'downloadUrl': f'{REL}{a["tag"]}/{a["files"][0][1]}', 'fileSize': mb(a['files'][0][2]), 'inLanguage': ['ko', 'en'],
                   'description': c['desc'], 'image': f'{B}/assets/dl/{a["img"]}-{lang}-1.webp',
                   'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'KRW' if lang == 'ko' else 'USD'},
                   'publisher': {'@type': 'Organization', 'name': t['site'], 'url': B + t['home']}},
                  {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                      {'@type': 'ListItem', 'position': 1, 'name': home[0], 'item': B + home[1]},
                      {'@type': 'ListItem', 'position': 2, 'name': hub[0], 'item': B + hub[1]},
                      {'@type': 'ListItem', 'position': 3, 'name': c['name'], 'item': url}]},
                  {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                      {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': x}} for q, x in c['faq']]}]
            urls.append((page(lang, slug, c['title'], c['desc'], c['h1'], c['lead'], [home, hub, (c['name'], '')],
                              dl_box(lang, slug) + c['body'] + fh + oh, ld, head), a['date']))
        ix = t['index']
        note = ('<p class="note">설치 파일은 GitHub의 홍라이프 저장소에서 바로 받아요. 아직 유료 코드 서명 인증서가 없어서 처음 실행할 때 운영체제가 한 번 확인을 물어봐요. 각 프로그램 페이지에 여는 방법과 파일 확인값(SHA-256)을 적어 두었어요.</p>'
                if lang == 'ko' else
                '<p class="note">Installers download directly from the Hong Life repository on GitHub. We don\'t have a paid code-signing certificate yet, so your computer asks once the first time you open a program. Each program page explains how to open it and lists SHA-256 checksums.</p>')
        body = '<section class="card"><div class="apps">' + ''.join(app_card(lang, s, True) for s in APPS) + f'</div>{note}</section>'
        ld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': ix['title'], 'url': f'{B}/{lang}/download/', 'inLanguage': lang},
              {'@context': 'https://schema.org', '@type': 'ItemList', 'itemListElement': [
                  {'@type': 'ListItem', 'position': i + 1, 'url': f'{B}/{lang}/download/{s}.html', 'name': t[s]['name']} for i, s in enumerate(APPS)]}]
        urls.append((page(lang, 'index', ix['title'], ix['desc'], ix['h1'], ix['lead'], [home, (t['hub'], '')], body, ld, head), TODAY))
    smf = os.path.join(root, 'sitemap.xml')
    if os.path.isfile(smf):
        sm = open(smf, encoding='utf-8').read()
        add = ''.join(f'<url><loc>{u}</loc><lastmod>{d}</lastmod></url>' for u, d in urls if f'<loc>{u}</loc>' not in sm)
        open(smf, 'w', encoding='utf-8').write(sm.replace('</urlset>', add + '</urlset>', 1))
    print('download pages:', len(urls))


if __name__ == '__main__':
    main()
