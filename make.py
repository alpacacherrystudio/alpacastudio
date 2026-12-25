import pathlib
CSS='''body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans KR",Arial,sans-serif;line-height:1.7;margin:24px auto;padding:0 16px;max-width:760px;color:#222}h2{margin-top:32px}hr{margin:40px 0}'''
page=lambda t,b:f'<!DOCTYPE html>\n<html lang="ko">\n<head>\n<meta charset="UTF-8">\n<title>{t}</title>\n<meta name="viewport" content="width=device-width, initial-scale=1.0">\n<style>{CSS}</style>\n</head>\n<body>\n{b}\n</body>\n</html>\n'
D=pathlib.Path(__file__).parent/'docs'
L='https://policies.google.com/privacy'; Y='https://www.youtube.com/t/terms'; P='https://myaccount.google.com/permissions'; M='support@alpacacherrystudio.com'
D.joinpath('index.html').write_text(page('Alpaca Studio',f'''<h1>Alpaca Studio</h1>
<p>Alpaca &amp; Cherry Studio 운영자가 자기 영상을 편집하고, 자기 YouTube · Instagram · Threads 계정에 올리려고 쓰는 개인용 도구입니다. 운영자의 컴퓨터에서만 실행되며, 다른 사람에게 배포하거나 회원가입을 받지 않습니다.</p>
<p><a href="privacy-policy.html">개인정보처리방침 (Privacy Policy)</a> · <a href="https://alpacacherrystudio.com/">Alpaca &amp; Cherry Studio</a></p>
<hr>
<p>Alpaca Studio is a personal tool that the operator of Alpaca &amp; Cherry Studio uses to edit videos and upload them to the operator's own YouTube, Instagram and Threads accounts. It runs only on the operator's computer. It is not distributed and has no sign-up.</p>
<p>Contact: <a href="mailto:{M}">{M}</a></p>'''),encoding='utf-8')
D.joinpath('privacy-policy.html').write_text(page('Alpaca Studio 개인정보처리방침',f'''<h1>Alpaca Studio 개인정보처리방침</h1>
<p><strong>시행일</strong>: 2026년 12월 26일</p>
<p>Alpaca Studio(이하 "도구")는 Alpaca &amp; Cherry Studio 운영자가 자기 영상을 자기 계정에 올리려고 쓰는 개인용 도구입니다. 운영자의 컴퓨터에서만 실행되며, 다른 사람에게 배포하지 않습니다.</p>
<h2>1. 다루는 정보</h2>
<ul>
<li><strong>연결 정보</strong>: 운영자가 직접 허용한 YouTube · Instagram · Threads 계정의 접근 토큰, 계정 이름과 ID</li>
<li><strong>올리는 내용</strong>: 운영자가 고른 영상 · 그림 · 제목 · 설명</li>
<li><strong>숫자</strong>: 운영자가 올린 YouTube 영상의 공개 통계(조회수 · 좋아요 수 · 댓글 수 등)</li>
</ul>
<p>다른 사람의 계정 정보나 댓글 작성자 정보는 모으지 않습니다.</p>
<h2>2. 쓰는 곳</h2>
<p>운영자의 영상을 운영자의 계정에 올리거나 공개 시각을 예약하고, 올린 영상의 숫자를 보는 데만 씁니다. 광고나 이용자 분석에 쓰지 않으며, 인공지능 모델 학습에도 쓰지 않습니다.</p>
<h2>3. 저장과 삭제</h2>
<p>연결 정보와 숫자는 운영자의 컴퓨터에만 저장합니다. 연결을 해제하면 접근 토큰을 지웁니다.</p>
<h2>4. 제3자 제공</h2>
<p>정보를 팔지 않습니다. 영상과 설명은 운영자가 고른 플랫폼(YouTube, Instagram, Threads)으로 보냅니다. 새 글의 초안을 쓸 때 운영자가 올린 게시물의 제목과 숫자를 AI 서비스(Anthropic Claude)에 보낼 수 있습니다. 접근 토큰은 보내지 않습니다.</p>
<h2>5. YouTube API 서비스</h2>
<p>이 도구는 YouTube API 서비스를 사용합니다. 사용할 때 <a href="{Y}">YouTube 서비스 약관</a>이 적용되며, Google이 정보를 다루는 방법은 <a href="{L}">Google 개인정보처리방침</a>에 있습니다. 허용한 권한은 <a href="{P}">Google 계정의 연결된 앱</a>에서 언제든지 취소할 수 있습니다.</p>
<p>Google API로 받은 정보의 사용은 제한적 사용 요건을 포함한 <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API 서비스 사용자 데이터 정책</a>을 따릅니다.</p>
<h2>6. 문의</h2>
<p>Alpaca &amp; Cherry Studio · <a href="mailto:{M}">{M}</a></p>
<p>내용이 바뀌면 이 페이지에 알립니다.</p>
<hr>
<h1>Privacy Policy (English)</h1>
<p><strong>Effective date</strong>: December 26, 2026</p>
<p>Alpaca Studio is a personal tool used only by the operator of Alpaca &amp; Cherry Studio, on the operator's own computer, to upload the operator's videos to the operator's own accounts. It is not distributed to others.</p>
<ul>
<li><strong>Data handled</strong>: access tokens, account names and IDs for the accounts the operator connects; the videos, images, titles and descriptions the operator chooses; public statistics of the operator's own YouTube videos. We do not collect other people's account data.</li>
<li><strong>Use</strong>: only to upload and schedule the operator's content and to view its statistics. It is not used for advertising, profiling or training AI models.</li>
<li><strong>Storage</strong>: only on the operator's computer. Tokens are deleted when the account is disconnected.</li>
<li><strong>Sharing</strong>: data is not sold. Content is sent to the platforms the operator chooses. When drafting new posts, the titles and statistics of the operator's own posts may be sent to an AI service (Anthropic Claude). Access tokens are never sent.</li>
</ul>
<p>This tool uses YouTube API Services. The <a href="{Y}">YouTube Terms of Service</a> and the <a href="{L}">Google Privacy Policy</a> apply. Access can be revoked at any time in <a href="{P}">Google Account permissions</a>.</p>
<p>Alpaca Studio's use of information received from Google APIs adheres to the <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a>, including the Limited Use requirements.</p>
<p>Contact: <a href="mailto:{M}">{M}</a></p>'''),encoding='utf-8')
