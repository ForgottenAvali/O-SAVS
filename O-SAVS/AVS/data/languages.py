import logging, re

from typing import NamedTuple


class Language(NamedTuple):
    code: str
    emoji: str
    native: str
    english: str
    title: str
    about_heading: str
    about: str
    how_heading: str
    steps: tuple
    done: str

SITE = "[vrchat.com](https://vrchat.com/home)"

_LANGUAGES = (
    Language(
        "en", "🇺🇸", "English", "English",
        "VRChat 18+ Verification",
        "About Verification",
        "To age verify yourself, you must verify that your VRChat account is **age verified**.",
        "Instructions",
        (
            "Sign into {site}",
            "Go to your profile and copy the link to it",
            "Click the `Age Verify` button and input the link you copied",
            "After clicking submit, we will give you a code. Input that code into your VRChat bio",
            "Click the `I've updated my profile` button",
        ),
        "If you did it all correctly, you will be age verified in this server and any other server using O-SAVS.",
    ),
    Language(
        "de", "🇩🇪", "Deutsch", "German",
        "VRChat 18+ Verifizierung",
        "Über die Verifizierung",
        "Um dein Alter zu verifizieren, musst du bestätigen, dass dein VRChat-Konto **altersverifiziert** ist.",
        "Anleitung",
        (
            "Melde dich auf {site} an",
            "Gehe zu deinem Profil und kopiere den Link dazu",
            "Klicke auf den Button `Alter verifizieren` und füge den kopierten Link ein",
            "Nach dem Absenden erhältst du einen Code. Trage diesen Code in deine VRChat-Bio ein",
            "Klicke anschließend auf den Button `Ich habe mein Profil aktualisiert`",
        ),
        "Wenn alles richtig war, bist du auf diesem Server und auf jedem anderen Server, der O-SAVS nutzt, altersverifiziert.",
    ),
    Language(
        "es", "🇪🇸", "Español", "Spanish",
        "Verificación de edad +18 de VRChat",
        "Acerca de la verificación",
        "Para verificar tu edad, debes comprobar que tu cuenta de VRChat tiene la **edad verificada**.",
        "Instrucciones",
        (
            "Inicia sesión en {site}",
            "Ve a tu perfil y copia el enlace",
            "Pulsa el botón `Verificar edad` y pega el enlace que copiaste",
            "Tras enviarlo, te daremos un código. Escríbelo en la biografía de tu VRChat",
            "Pulsa el botón `He actualizado mi perfil`",
        ),
        "Si lo hiciste todo bien, tu edad quedará verificada en este servidor y en cualquier otro que use O-SAVS.",
    ),
    Language(
        "es-419", "🇲🇽", "Español (Latinoamérica)", "Spanish (LATAM)",
        "Verificación de edad 18+ de VRChat",
        "Acerca de la verificación",
        "Para verificar tu edad, debes confirmar que tu cuenta de VRChat cuenta con **verificación de edad**.",
        "Instrucciones",
        (
            "Inicia sesión en {site}",
            "Ve a tu perfil y copia el enlace",
            "Haz clic en el botón `Verificar edad` y pega el enlace que copiaste",
            "Después de enviarlo, te daremos un código. Colócalo en la biografía de tu VRChat",
            "Haz clic en el botón `Ya actualicé mi perfil`",
        ),
        "Si hiciste todo correctamente, tu edad quedará verificada en este servidor y en cualquier otro que use O-SAVS.",
    ),
    Language(
        "it", "🇮🇹", "Italiano", "Italian",
        "Verifica dell'età 18+ di VRChat",
        "Informazioni sulla verifica",
        "Per verificare la tua età, devi confermare che il tuo account VRChat sia **verificato per età**.",
        "Istruzioni",
        (
            "Accedi a {site}",
            "Vai al tuo profilo e copia il link",
            "Clicca sul pulsante `Verifica età` e incolla il link che hai copiato",
            "Dopo l'invio ti daremo un codice. Inseriscilo nella bio del tuo profilo VRChat",
            "Clicca sul pulsante `Ho aggiornato il mio profilo`",
        ),
        "Se hai fatto tutto correttamente, la tua età sarà verificata in questo server e in qualsiasi altro server che usa O-SAVS.",
    ),
    Language(
        "hu", "🇭🇺", "Magyar", "Hungarian",
        "VRChat 18+ korellenőrzés",
        "A hitelesítésről",
        "A korod igazolásához meg kell erősítened, hogy a VRChat-fiókod **életkor-ellenőrzött**.",
        "Útmutató",
        (
            "Jelentkezz be a {site} oldalra",
            "Menj a profilodra, és másold ki a hivatkozását",
            "Kattints a(z) `Korellenőrzés` gombra, és illeszd be a kimásolt hivatkozást",
            "A beküldés után kapsz egy kódot. Írd be ezt a kódot a VRChat-bioba",
            "Kattints a(z) `Frissítettem a profilomat` gombra",
        ),
        "Ha mindent jól csináltál, ezen a szerveren és minden más, O-SAVS-t használó szerveren is igazolt lesz a korod.",
    ),
    Language(
        "nl", "🇳🇱", "Nederlands", "Dutch",
        "VRChat 18+ verificatie",
        "Over verificatie",
        "Om je leeftijd te verifiëren, moet je bevestigen dat je VRChat-account **leeftijdsgeverifieerd** is.",
        "Instructies",
        (
            "Log in op {site}",
            "Ga naar je profiel en kopieer de link ernaartoe",
            "Klik op de knop `Leeftijd verifiëren` en plak de link die je hebt gekopieerd",
            "Na het versturen krijg je een code. Plaats die code in je VRChat-bio",
            "Klik op de knop `Ik heb mijn profiel bijgewerkt`",
        ),
        "Als je alles goed hebt gedaan, ben je leeftijdsgeverifieerd op deze server en op elke andere server die O-SAVS gebruikt.",
    ),
    Language(
        "pl", "🇵🇱", "Polski", "Polish",
        "Weryfikacja wieku 18+ w VRChat",
        "O weryfikacji",
        "Aby zweryfikować swój wiek, musisz potwierdzić, że Twoje konto VRChat ma **zweryfikowany wiek**.",
        "Instrukcja",
        (
            "Zaloguj się na {site}",
            "Przejdź do swojego profilu i skopiuj link do niego",
            "Kliknij przycisk `Zweryfikuj wiek` i wklej skopiowany link",
            "Po zatwierdzeniu otrzymasz kod. Wpisz go w opisie (bio) swojego profilu VRChat",
            "Kliknij przycisk `Profil został zaktualizowany`",
        ),
        "Jeśli wszystko poszło dobrze, Twój wiek zostanie zweryfikowany na tym serwerze i na każdym innym serwerze korzystającym z O-SAVS.",
    ),
    Language(
        "pt-BR", "🇧🇷", "Português (Brasil)", "Portuguese (Brazil)",
        "Verificação de idade 18+ do VRChat",
        "Sobre a verificação",
        "Para verificar sua idade, você precisa confirmar que sua conta do VRChat tem a **idade verificada**.",
        "Instruções",
        (
            "Entre em {site}",
            "Vá até o seu perfil e copie o link dele",
            "Clique no botão `Verificar idade` e cole o link que você copiou",
            "Depois de enviar, você receberá um código. Coloque esse código na bio do seu VRChat",
            "Clique no botão `Atualizei meu perfil`",
        ),
        "Se você fez tudo certo, sua idade será verificada neste servidor e em qualquer outro que use o O-SAVS.",
    ),
    Language(
        "ro", "🇷🇴", "Română", "Romanian",
        "Verificare de vârstă 18+ VRChat",
        "Despre verificare",
        "Pentru a-ți verifica vârsta, trebuie să confirmi că **vârsta contului tău VRChat este verificată**.",
        "Instrucțiuni",
        (
            "Conectează-te la {site}",
            "Mergi la profilul tău și copiază linkul către acesta",
            "Apasă butonul `Verifică vârsta` și lipește linkul copiat",
            "După trimitere, vei primi un cod. Introdu acel cod în bio-ul tău VRChat",
            "Apasă butonul `Mi-am actualizat profilul`",
        ),
        "Dacă ai făcut totul corect, vârsta ta va fi verificată pe acest server și pe orice alt server care folosește O-SAVS.",
    ),
    Language(
        "sv", "🇸🇪", "Svenska", "Swedish",
        "VRChat 18+-verifiering",
        "Om verifiering",
        "För att verifiera din ålder måste du bekräfta att ditt VRChat-konto är **åldersverifierat**.",
        "Instruktioner",
        (
            "Logga in på {site}",
            "Gå till din profil och kopiera länken till den",
            "Klicka på knappen `Verifiera ålder` och klistra in länken du kopierade",
            "När du har skickat in får du en kod. Skriv in koden i din VRChat-bio",
            "Klicka på knappen `Jag har uppdaterat min profil`",
        ),
        "Om du gjorde allt rätt är du åldersverifierad på den här servern och på alla andra servrar som använder O-SAVS.",
    ),
    Language(
        "vi", "🇻🇳", "Tiếng Việt", "Vietnamese",
        "Xác minh độ tuổi 18+ VRChat",
        "Về việc xác minh",
        "Để xác minh độ tuổi, bạn phải xác nhận rằng tài khoản VRChat của mình đã được **xác minh độ tuổi**.",
        "Hướng dẫn",
        (
            "Đăng nhập vào {site}",
            "Vào hồ sơ của bạn và sao chép liên kết đến hồ sơ đó",
            "Nhấn nút `Xác minh độ tuổi` và dán liên kết bạn vừa sao chép",
            "Sau khi gửi, chúng tôi sẽ cấp cho bạn một mã. Hãy dán mã đó vào phần tiểu sử (bio) VRChat của bạn",
            "Nhấn nút `Tôi đã cập nhật hồ sơ`",
        ),
        "Nếu bạn làm đúng tất cả, độ tuổi của bạn sẽ được xác minh trong máy chủ này và mọi máy chủ khác dùng O-SAVS.",
    ),
    Language(
        "tr", "🇹🇷", "Türkçe", "Turkish",
        "VRChat 18+ Doğrulama",
        "Doğrulama Hakkında",
        "Yaşını doğrulamak için VRChat hesabının **yaş doğrulamalı** olduğunu kanıtlaman gerekir.",
        "Talimatlar",
        (
            "{site} adresinde oturum aç",
            "Profiline git ve profilinin bağlantısını kopyala",
            "`Yaşı Doğrula` düğmesine tıkla ve kopyaladığın bağlantıyı yapıştır",
            "Gönderdikten sonra sana bir kod vereceğiz. Bu kodu VRChat biyografine yaz",
            "`Profilimi güncelledim` düğmesine tıkla",
        ),
        "Her şeyi doğru yaptıysan, bu sunucuda ve O-SAVS kullanan diğer tüm sunucularda yaşın doğrulanmış olacak.",
    ),
    Language(
        "cs", "🇨🇿", "Čeština", "Czech",
        "Ověření věku 18+ ve VRChatu",
        "O ověření",
        "Chceš-li ověřit svůj věk, musíš potvrdit, že tvůj účet VRChat má **ověřený věk**.",
        "Postup",
        (
            "Přihlas se na {site}",
            "Přejdi na svůj profil a zkopíruj odkaz na něj",
            "Klikni na tlačítko `Ověřit věk` a vlož zkopírovaný odkaz",
            "Po odeslání ti přidělíme kód. Vlož tento kód do bia svého profilu ve VRChatu",
            "Klikni na tlačítko `Profil byl aktualizován`",
        ),
        "Pokud vše proběhlo správně, bude tvůj věk ověřen na tomto serveru i na všech dalších serverech používajících O-SAVS.",
    ),
    Language(
        "ru", "🇷🇺", "Русский", "Russian",
        "Подтверждение возраста 18+ в VRChat",
        "О верификации",
        "Чтобы подтвердить свой возраст, убедитесь, что ваш аккаунт VRChat **прошёл верификацию возраста**.",
        "Инструкция",
        (
            "Войдите на {site}",
            "Откройте свой профиль и скопируйте ссылку на него",
            "Нажмите кнопку `Подтвердить возраст` и вставьте скопированную ссылку",
            "После отправки мы выдадим вам код. Вставьте этот код в описание (bio) вашего профиля VRChat",
            "Нажмите кнопку `Профиль обновлён`",
        ),
        "Если всё сделано правильно, ваш возраст будет подтверждён на этом сервере и на любом другом сервере, использующем O-SAVS.",
    ),
    Language(
        "uk", "🇺🇦", "Українська", "Ukrainian",
        "Підтвердження віку 18+ у VRChat",
        "Про верифікацію",
        "Щоб підтвердити свій вік, переконайтеся, що ваш обліковий запис VRChat **пройшов верифікацію віку**.",
        "Інструкція",
        (
            "Увійдіть на {site}",
            "Відкрийте свій профіль і скопіюйте посилання на нього",
            "Натисніть кнопку `Підтвердити вік` і вставте скопійоване посилання",
            "Після надсилання ми видамо вам код. Вставте цей код в опис (bio) вашого профілю VRChat",
            "Натисніть кнопку `Профіль оновлено`",
        ),
        "Якщо все зроблено правильно, ваш вік буде підтверджено на цьому сервері та на будь-якому іншому сервері, що використовує O-SAVS.",
    ),
    Language(
        "th", "🇹🇭", "ไทย", "Thai",
        "การยืนยันอายุ 18+ ของ VRChat",
        "เกี่ยวกับการยืนยัน",
        "หากต้องการยืนยันอายุ คุณต้องยืนยันว่าบัญชี VRChat ของคุณ **ผ่านการยืนยันอายุแล้ว**",
        "วิธีการ",
        (
            "ลงชื่อเข้าใช้ที่ {site}",
            "ไปที่โปรไฟล์ของคุณ แล้วคัดลอกลิงก์โปรไฟล์",
            "กดปุ่ม `ยืนยันอายุ` แล้ววางลิงก์ที่คัดลอกไว้",
            "หลังจากกดส่ง เราจะให้รหัสแก่คุณ ให้นำรหัสนั้นไปใส่ในประวัติย่อ (bio) ของ VRChat",
            "กดปุ่ม `ฉันอัปเดตโปรไฟล์แล้ว`",
        ),
        "หากทำทุกอย่างถูกต้อง คุณจะได้รับการยืนยันอายุในเซิร์ฟเวอร์นี้และเซิร์ฟเวอร์อื่นที่ใช้ O-SAVS",
    ),
    Language(
        "zh-CN", "🇨🇳", "简体中文", "Chinese (Simplified)",
        "VRChat 18+ 年龄验证",
        "关于验证",
        "要验证你的年龄，你需要确认你的 VRChat 账号已**通过年龄验证**。",
        "操作说明",
        (
            "登录 {site}",
            "进入你的个人资料并复制其链接",
            "点击 `验证年龄` 按钮并粘贴你复制的链接",
            "提交后，我们会给你一个验证码。请把该验证码填写到你的 VRChat 简介中",
            "点击 `我已更新个人资料` 按钮",
        ),
        "如果一切操作正确，你将在本服务器以及所有使用 O-SAVS 的其他服务器中通过年龄验证。",
    ),
    Language(
        "zh-TW", "🇹🇼", "繁體中文", "Chinese (Traditional)",
        "VRChat 18+ 年齡驗證",
        "關於驗證",
        "要驗證你的年齡，你需要確認你的 VRChat 帳號已**通過年齡驗證**。",
        "操作說明",
        (
            "登入 {site}",
            "前往你的個人檔案並複製其連結",
            "點擊 `驗證年齡` 按鈕並貼上你複製的連結",
            "提交後，我們會給你一組驗證碼。請將該驗證碼填寫到你的 VRChat 個人簡介中",
            "點擊 `我已更新個人檔案` 按鈕",
        ),
        "如果一切操作正確，你將在本伺服器以及所有使用 O-SAVS 的其他伺服器中通過年齡驗證。",
    ),
    Language(
        "ja", "🇯🇵", "日本語", "Japanese",
        "VRChat 18歳以上の年齢確認",
        "認証について",
        "年齢を認証するには、お使いの VRChat アカウントが**年齢確認済み**であることを確認する必要があります。",
        "手順",
        (
            "{site} にサインインします",
            "自分のプロフィールを開き、そのリンクをコピーします",
            "`年齢を認証` ボタンを押し、コピーしたリンクを貼り付けます",
            "送信後、コードが発行されます。そのコードを VRChat の自己紹介（bio）に入力します",
            "`プロフィールを更新しました` ボタンを押します",
        ),
        "すべて正しく行えば、このサーバーおよび O-SAVS を使用している他のすべてのサーバーで年齢確認が完了します。",
    ),
    Language(
        "ko", "🇰🇷", "한국어", "Korean",
        "VRChat 18+ 연령 인증",
        "인증 안내",
        "연령을 인증하려면 VRChat 계정이 **연령 인증을 완료한 상태**여야 합니다.",
        "진행 방법",
        (
            "{site}에 로그인합니다",
            "내 프로필로 이동해 프로필 링크를 복사합니다",
            "`연령 인증` 버튼을 누르고 복사한 링크를 붙여 넣습니다",
            "제출하면 코드를 드립니다. 해당 코드를 VRChat 소개(bio)에 입력하세요",
            "`프로필을 업데이트했습니다` 버튼을 누릅니다",
        ),
        "모두 올바르게 진행하셨다면 이 서버와 O-SAVS를 사용하는 다른 모든 서버에서 연령 인증이 완료됩니다.",
    ),
    Language(
        "fr", "🇫🇷", "Français", "French",
        "Vérification d'âge 18+ VRChat",
        "À propos de la vérification",
        "Pour vérifier votre âge, vous devez confirmer que votre compte VRChat est **vérifié par âge**.",
        "Instructions",
        (
            "Connectez-vous sur {site}",
            "Accédez à votre profil et copiez le lien",
            "Cliquez sur le bouton `Vérifier l'âge` et collez le lien copié",
            "Après l'envoi, nous vous donnerons un code. Saisissez ce code dans votre bio VRChat",
            "Cliquez sur le bouton `J'ai mis à jour mon profil`",
        ),
        "Si tout a été fait correctement, votre âge sera vérifié sur ce serveur et sur tout autre serveur utilisant O-SAVS.",
    ),
    Language(
        "ar", "🇸🇦", "العربية", "Arabic",
        "التحقق من العمر +18 لـ VRChat",
        "حول التحقق",
        "للتحقق من عمرك، يجب التأكد من أن حساب VRChat الخاص بك **موثق العمر**.",
        "التعليمات",
        (
            "تسجيل الدخول إلى {site}",
            "انتقل إلى ملفك الشخصي وانسخ الرابط الخاص به",
            "انقر على زر `التحقق من العمر` وقم بلصق الرابط الذي نسخته",
            "بعد إرسال الرابط، سنمنحك رمزًا. أدخل هذا الرمز في السيرة الذاتية (bio) الخاصة بك في VRChat",
            "انقر على زر `لقد قمت بتحديث ملفي الشخصي`",
        ),
        "إذا قمت بكل شيء بشكل صحيح، سيتم التحقق من عمرك في هذا الخادم وأي خادم آخر يستخدم O-SAVS.",
    ),
    Language(
        "id", "🇮🇩", "Bahasa Indonesia", "Indonesian",
        "Verifikasi Usia 18+ VRChat",
        "Tentang Verifikasi",
        "Untuk memverifikasi usia Anda, Anda harus mengonfirmasi bahwa akun VRChat Anda telah **terverifikasi usianya**.",
        "Petunjuk",
        (
            "Masuk ke {site}",
            "Buka profil Anda dan salin tautannya",
            "Klik tombol `Verifikasi Usia` dan tempelkan tautan yang telah disalin",
            "Setelah dikirim, kami akan memberikan kode. Masukkan kode tersebut ke dalam bio VRChat Anda",
            "Klik tombol `Saya sudah memperbarui profil saya`",
        ),
        "Jika Anda melakukannya dengan benar, usia Anda akan terverifikasi di server ini dan server lain yang menggunakan O-SAVS.",
    ),
    Language(
        "pt-PT", "🇵🇹", "Português (Portugal)", "Portuguese (Portugal)",
        "Verificação de idade 18+ do VRChat",
        "Sobre a verificação",
        "Para verificar a sua idade, precisa de confirmar que a sua conta do VRChat tem a **idade verificada**.",
        "Instruções",
        (
            "Inicie sessão em {site}",
            "Vá ao seu perfil e copie a ligação para o mesmo",
            "Clique no botão `Verificar idade` e cole a ligação que copiou",
            "Após o envio, daremos um código. Insira esse código na bio do seu VRChat",
            "Clique no botão `Atualizei o meu perfil`",
        ),
        "Se fez tudo corretamente, a sua idade será verificada neste servidor e em qualquer outro que use o O-SAVS.",
    ),
    Language(
        "fil", "🇵🇭", "Tagalog", "Filipino",
        "Pag-verify ng Edad 18+ sa VRChat",
        "Tungkol sa Pag-verify",
        "Upang mai-verify ang iyong edad, kailangan mong kumpirmahin na ang iyong VRChat account ay **age verified**.",
        "Mga Tagubilin",
        (
            "Mag-sign in sa {site}",
            "Pumunta sa iyong profile at kopyahin ang link nito",
            "I-click ang button na `Veripikahin ang Edad` at i-paste ang link na kinopya mo",
            "Pagkatapos ipadala, bibigyan ka namin ng code. Ilagay ang code na iyon sa iyong VRChat bio",
            "I-click ang button na `Na-update ko na ang aking profile`",
        ),
        "Kung tama ang lahat ng iyong ginawa, maaari nang ma-verify ang iyong edad sa server na ito at sa alinmang server na gumagamit ng O-SAVS.",
    ),
    Language(
        "he", "🇮🇱", "עברית", "Hebrew",
        "אימות גיל 18+ ב-VRChat",
        "על האימות",
        "כדי לאמת את גילך, עליך לאשר שחשבון ה-VRChat שלך **מאומת גיל**.",
        "הוראות",
        (
            "התחבר ל-{site}",
            "עבור לפרופיל שלך והעתק את הקישור אליו",
            "לחץ על הלחצן `אימות גיל` והדבק את הקישור שהעתקת",
            "לאחר השליחה, נקבל קוד. הזן את הקוד הזה בביו (bio) של ה-VRChat שלך",
            "לחץ על הלחצן `עדכנתי את הפרופיל שלי`",
        ),
        "אם עשית הכל נכון, גילך יאומת בשרת זה ובכל שרת אחר המשתמש ב-O-SAVS.",
    ),
    Language(
        "fi", "🇫🇮", "Suomi", "Finnish",
        "VRChat 18+ -iän vahvistus",
        "Tietoa vahvistuksesta",
        "Vahvistaaksesi ikäsi sinun on varmistettava, että VRChat-tilisi on **ikäen vahvistettu**.",
        "Ohjeet",
        (
            "Kirjaudu sisään osoitteessa {site}",
            "Mene profiiliisi ja kopioi sen linkki",
            "Napsauta `Vahvista ikä` -painiketta ja liitä kopioimasi linkki",
            "Lähetyksen jälkeen saat koodin. Syötä tämä koodi VRChat-biografiaasi",
            "Napsauta `Olen päivittänyt profiilini` -painiketta",
        ),
        "Jos teit kaiken oikein, ikäsi on vahvistettu tällä palvelimella ja kaikilla muilla O-SAVS-järjestelmää käyttävillä palvelimilla.",
    ),
    Language(
        "ms", "🇲🇾", "Bahasa Melayu", "Malay",
        "Pengesahan Umur 18+ VRChat",
        "Mengenai Pengesahan",
        "Untuk mengesahkan umur anda, anda mesti mengesahkan bahawa akaun VRChat anda telah **disahkan umur**.",
        "Arahan",
        (
            "Log masuk ke {site}",
            "Pergi ke profil anda dan salin pautan ke profil tersebut",
            "Klik butang `Sahkan Umur` dan tampal pautan yang anda salin",
            "Selepas menghantar, kami akan memberikan anda satu kod. Masukkan kod tersebut ke dalam bio VRChat anda",
            "Klik butang `Saya telah mengemas kini profil saya`",
        ),
        "Jika anda melakukan semuanya dengan betul, umur anda akan disahkan di pelayan ini dan mana-mana pelayan lain yang menggunakan O-SAVS.",
    ),
    Language(
        "sk", "🇸🇰", "Slovenčina", "Slovak",
        "Overenie veku 18+ vo VRChate",
        "O overení",
        "Ak chceš overiť svoj vek, musíš potvrdiť, že tvoj účet VRChat má **overený vek**.",
        "Postup",
        (
            "Prihlás sa na {site}",
            "Prejdi na svoj profil a skopíruj odkaz naň",
            "Klikni na tlačidlo `Overiť vek` a vlož skopírovaný odkaz",
            "Po odoslaní ti pridelíme kód. Vlož tento kód do bia svojho profilu vo VRChate",
            "Klikni na tlačidlo `Profil bol aktualizovaný`",
        ),
        "Ak všetko prebehlo správne, bude tvoj vek overený na tomto serveri aj na všetkých ďalších serveroch používajúcich O-SAVS.",
    ),
    Language(
        "hi", "🇮🇳", "हिन्दी", "Hindi",
        "VRChat 18+ सत्यापन",
        "सत्यापन के बारे में",
        "अपने VRChat खाते की आयु सत्यापित करने के लिए, आपको यह पुष्टि करनी होगी कि आपका खाता **आयु सत्यापित (age verified)** है।",
        "निर्देश",
        (
            "{site} पर साइन इन करें",
            "अपनी प्रोफ़ाइल पर जाएं और उसका लिंक कॉपी करें",
            "`आयु सत्यापित करें` बटन पर क्लिक करें और जो लिंक आपने कॉपी किया है उसे दर्ज करें",
            "सबमिट करने के बाद, हम आपको एक कोड देंगे। उस कोड को अपने VRChat बायो में दर्ज करें",
            "`मैंने अपनी प्रोफ़ाइल अपडेट कर ली है` बटन पर क्लिक करें",
        ),
        "यदि आपने यह सब सही ढंग से किया है, तो इस सर्वर और O-SAVS का उपयोग करने वाले किसी अन्य सर्वर पर आपकी आयु सत्यापित हो जाएगी।",
    ),
    Language(
        "el", "🇬🇷", "Ελληνικά", "Greek",
        "Επαλήθευση ηλικίας 18+ στο VRChat",
        "Σχετικά με την επαλήθευση",
        "Για να επαληθεύσετε την ηλικία σας, πρέπει να επιβεβαιώσετε ότι ο λογαριασμός σας στο VRChat είναι **επαληθευμένος ως προς την ηλικία**.",
        "Οδηγίες",
        (
            "Συνδεθείτε στο {site}",
            "Μεταβείτε στο προφίλ σας και αντιγράψτε τον σύνδεσμο",
            "Κάντε κλικ στο κουμπί `Επαλήθευση ηλικίας` και επικολλήστε τον σύνδεσμο που αντιγράψατε",
            "Μετά την υποβολή, θα σας δώσουμε έναν κωδικό. Εισαγάγετε αυτόν τον κωδικό στο βιογραφικό (bio) του VRChat",
            "Κάντε κλικ στο κουμπί `Ενημέρωσα το προφίλ μου`",
        ),
        "Εάν τα κάνατε όλα σωστά, η ηλικία σας θα επαληθευτεί σε αυτόν τον διακομιστή και σε οποιονδήποτε άλλο διακομιστή χρησιμοποιεί το O-SAVS.",
    ),
    Language(
        "da", "🇩🇰", "Dansk", "Danish",
        "VRChat 18+ aldersverifikation",
        "Om verifikation",
        "For at bekræfte din alder skal du bekræfte, at din VRChat-konto er **aldersverificeret**.",
        "Instruktioner",
        (
            "Log ind på {site}",
            "Gå til din profil og kopier linket til den",
            "Klik på knappen `Bekræft alder` og indsæt det link, du kopierede",
            "Når du har sendt, giver vi dig en kode. Indtast den kode i din VRChat-bio",
            "Klik på knappen `Jeg har opdateret min profil`",
        ),
        "Hvis du gjorde alt korrekt, vil din alder være verificeret på denne server og enhver anden server, der bruger O-SAVS.",
    ),
    Language(
        "nb", "🇳🇴", "Norsk", "Norwegian",
        "VRChat 18+ aldersverifisering",
        "Om verifisering",
        "For å verifisere alderen din må du bekrefte at VRChat-kontoen din er **aldersverifisert**.",
        "Instruksjoner",
        (
            "Logg inn på {site}",
            "Gå til profilen din og kopier lenken til den",
            "Klikk på knappen `Bekreft alder` og lim inn lenken du kopierte",
            "Etter at du har sendt inn, gir vi deg en kode. Skriv inn koden i din VRChat-bio",
            "Klikk på knappen `Jeg har oppdatert profilen min`",
        ),
        "Hvis du gjorde alt riktig, vil alderen din bli verifisert på denne serveren og alle andre servere som bruker O-SAVS.",
    ),
    Language(
        "fa", "🇮🇷", "فارسی", "Persian",
        "تأیید سن +18 در VRChat",
        "درباره تأیید سن",
        "برای تأیید سن خود، باید تأیید کنید که حساب VRChat شما **تأیید سن شده** است.",
        "دستورالعمل‌ها",
        (
            "وارد {site} شوید",
            "به پروفایل خود بروید و لینک آن را کپی کنید",
            "روی دکمه `تأیید سن` کلیک کرده و لینکی را که کپی کرده‌اید جای‌گذاری کنید",
            "پس از ارسال، کدی به شما می‌دهیم. آن کد را در بیو (bio) VRChat خود وارد کنید",
            "روی دکمه `پروفایل خود را به‌روزرسانی کردم` کلیک کنید",
        ),
        "اگر همه مراحل را به درستی انجام داده باشید، سن شما در این سرور و هر سرور دیگری که از O-SAVS استفاده می‌کند تأیید می‌شود.",
    ),
    Language(
        "sr", "🇷🇸", "Српски", "Serbian",
        "Верификација провере старости 18+ за VRChat",
        "О верификацији",
        "Да бисте верификовали своје године, морате потврдити да је ваш VRChat налог **верификован по годинама**.",
        "Упутство",
        (
            "Пријавите се на {site}",
            "Идите на свој профил и копирајте линк до њега",
            "Кликните на дугме `Верификуј године` и налепите линк који сте копирали",
            "Након слања, даћемо вам код. Унесите тај код у свој VRChat био",
            "Кликните на дугме `Ажурирао/ла сам свој профил`",
        ),
        "Ако сте све урадили исправно, ваше године ће бити верификоване на овом серверу и на било ком другом серверу који користи O-SAVS.",
    ),
    Language(
        "hr", "🇭🇷", "Hrvatski", "Croatian",
        "VRChat potvrdivanje dobi 18+",
        "O potvrđivanju",
        "Kako biste potvrdili svoju dob, morate potvrditi da je vaš VRChat račun **potvrđene dobi**.",
        "Upute",
        (
            "Prijavite se na {site}",
            "Idite na svoj profil i kopirajte poveznicu do njega",
            "Kliknite na gumb `Potvrdi dob` i zalijepite poveznicu koju ste kopirali",
            "Nakon slanja, dat ćemo vam kod. Unesite taj kod u svoj VRChat bio",
            "Kliknite na gumb `Ažurirao/la sam svoj profil`",
        ),
        "Ako ste sve učinili ispravno, vaša će dob biti potvrđena na ovom poslužitelju i na bilo kojem drugom poslužitelju koji koristi O-SAVS.",
    ),
    Language(
        "bn", "🇧🇩", "বাংলা", "Bengali",
        "VRChat ১৮+ বয়স যাচাইকরণ",
        "যাচাইকরণ সম্পর্কে",
        "আপনার বয়স যাচাই করতে, আপনার VRChat অ্যাকাউন্টটি **বয়স যাচাইকৃত (age verified)** কিনা তা নিশ্চিত করতে হবে।",
        "নির্দেশনা",
        (
            "{site}-এ সাইন ইন করুন",
            "আপনার প্রোফাইলে যান এবং এর লিংকটি কপি করুন",
            "`বয়স যাচাই করুন` বোতামে ক্লিক করুন এবং আপনার কপি করা লিংকটি পেস্ট করুন",
            "জমা দেওয়ার পর, আমরা আপনাকে একটি কোড দেব। সেই কোডটি আপনার VRChat বায়োতে লিখুন",
            "`আমি আমার প্রোফাইল আপডেট করেছি` বোতামে ক্লিক করুন",
        ),
        "আপনি সব কিছু সঠিকভাবে সম্পন্ন করলে, এই সার্ভারে এবং O-SAVS ব্যবহারকারী অন্য যেকোনো সার্ভারে আপনার বয়স যাচাই করা হবে।",
    ),
    Language(
        "bg", "🇧🇬", "Български", "Bulgarian",
        "Потвърждение на възрастта 18+ в VRChat",
        "Относно потвърждението",
        "За да потвърдите възрастта си, трябва да потвърдите, че вашият профил в VRChat е **с потвърдена възраст**.",
        "Инструкции",
        (
            "Влезте в {site}",
            "Отидете в профила си и копирайте линка към него",
            "Натиснете бутона `Потвърди възрастта` и поставете копирания линк",
            "След изпращане ще ви дадем код. Въведете този код във вашата VRChat биография (bio)",
            "Натиснете бутона `Обнових профила си`",
        ),
        "Ако сте направили всичко правилно, възрастта ви ще бъде потвърдена на този сървър и на всеки друг сървър, използващ O-SAVS.",
    ),
    Language(
        "ca", "🇪🇸", "Català", "Catalan",
        "Verificació d'edat +18 de VRChat",
        "Sobre la verificació",
        "Per verificar la teva edat, has de confirmar que el teu compte de VRChat té l'**edat verificada**.",
        "Instruccions",
        (
            "Inicia sessió a {site}",
            "Vés al teu perfil i copia l'enllaç",
            "Clica al botó `Verifica l'edat` i enganxa l'enllaç que has copiat",
            "Després d'enviar-ho, et donarem un codi. Introdueix aquest codi a la biografia del teu VRChat",
            "Clica al botó `He actualitzat el meu perfil`",
        ),
        "Si ho has fet tot correctament, la teva edat quedarà verificada en aquest servidor i en qualsevol altre servidor que utilitzi O-SAVS.",
    ),
)

LANGUAGES: dict[str, Language] = {lang.code: lang for lang in _LANGUAGES}

DEFAULT_LANGUAGE = "en"

_START = {
    "en": ("Start Verification", "Click the **Age Verify** button to begin."),
    "de": ("Verifizierung starten", "Klicke auf den Button **Alter verifizieren**, um zu beginnen."),
    "es": ("Iniciar verificación", "Pulsa el botón **Verificar edad** para comenzar."),
    "es-419": ("Iniciar verificación", "Haz clic en el botón **Verificar edad** para comenzar."),
    "it": ("Avvia la verifica", "Clicca sul pulsante **Verifica età** per iniziare."),
    "hu": ("Hitelesítés indítása", "Kattints a(z) **Korellenőrzés** gombra a kezdéshez."),
    "nl": ("Verificatie starten", "Klik op de knop **Leeftijd verifiëren** om te beginnen."),
    "pl": ("Rozpocznij weryfikację", "Kliknij przycisk **Zweryfikuj wiek**, aby rozpocząć."),
    "pt-BR": ("Iniciar verificação", "Clique no botão **Verificar idade** para começar."),
    "ro": ("Începe verificarea", "Apasă butonul **Verifică vârsta** pentru a începe."),
    "sv": ("Starta verifiering", "Klicka på knappen **Verifiera ålder** för att börja."),
    "vi": ("Bắt đầu xác minh", "Nhấn nút **Xác minh độ tuổi** để bắt đầu."),
    "tr": ("Doğrulamayı Başlat", "Başlamak için **Yaşı Doğrula** düğmesine tıkla."),
    "cs": ("Zahájit ověření", "Začni kliknutím na tlačítko **Ověřit věk**."),
    "ru": ("Начать верификацию", "Нажмите кнопку **Подтвердить возраст**, чтобы начать."),
    "uk": ("Почати верифікацію", "Натисніть кнопку **Підтвердити вік**, щоб почати."),
    "th": ("เริ่มการยืนยัน", "กดปุ่ม **ยืนยันอายุ** เพื่อเริ่มต้น"),
    "zh-CN": ("开始验证", "点击 **验证年龄** 按钮开始。"),
    "zh-TW": ("開始驗證", "點擊 **驗證年齡** 按鈕開始。"),
    "ja": ("認証を開始", "**年齢を認証** ボタンを押して開始します。"),
    "ko": ("인증 시작", "**연령 인증** 버튼을 눌러 시작하세요."),
    "fr": ("Démarrer la vérification", "Cliquez sur le bouton **Vérifier l'âge** pour commencer."),
    "ar": ("بدء التحقق", "انقر على زر **التحقق من العمر** للبدء."),
    "id": ("Mulai Verifikasi", "Klik tombol **Verifikasi Usia** untuk memulai."),
    "pt-PT": ("Iniciar verificação", "Clique no botão **Verificar idade** para começar."),
    "fil": ("Simulan ang Pag-verify", "I-click ang button na **Veripikahin ang Edad** upang magsimula."),
    "he": ("התחל אימות", "לחץ על הלחצן **אימות גיל** כדי להתחיל."),
    "fi": ("Aloita vahvistus", "Napsauta **Vahvista ikä** -painiketta aloittaaksesi."),
    "ms": ("Mula Pengesahan", "Klik butang **Sahkan Umur** untuk bermula."),
    "sk": ("Zahájiť overenie", "Klikni na tlačidlo **Overiť vek** pre začatie."),
    "hi": ("सत्यापन शुरू करें", "शुरू करने के लिए **आयु सत्यापित करें** बटन पर क्लिक करें।"),
    "el": ("Έναρξη επαλήθευσης", "Κάντε κλικ στο κουμπί **Επαλήθευση ηλικίας** για να ξεκινήσετε."),
    "da": ("Start verifikation", "Klik på knappen **Bekræft alder** for at starte."),
    "nb": ("Start verifisering", "Klikk på knappen **Bekreft alder** for å starte."),
    "fa": ("شروع تأیید", "برای شروع روی دکمه **تأیید سن** کلیک کنید."),
    "sr": ("Започни верификацију", "Кликните на дугме **Верификуј године** да бисте започели."),
    "hr": ("Započni potvrđivanje", "Kliknite na gumb **Potvrdi dob** kako biste započeli."),
    "bn": ("যাচাইকরণ শুরু করুন", "শুরু করতে **বয়স যাচাই করুন** বোতামে ক্লিক করুন।"),
    "bg": ("Започни потвърждение", "Натиснете бутона **Потвърди възрастта**, за да започнете."),
    "ca": ("Inicia la verificació", "Clica al botó **Verifica l'edat** per començar."),
}

def describe_language(lang: Language, default_code) -> str:
    return f"{lang.english} (default)" if lang.code == (default_code or DEFAULT_LANGUAGE) else lang.english

def get_language(code):
    return LANGUAGES.get(code) or HIDDEN_LANGUAGES.get(code) or LANGUAGES[DEFAULT_LANGUAGE]

_BUTTONS = {
    "en": ("Age Verify", "I've updated my profile"),
    "de": ("Alter verifizieren", "Ich habe mein Profil aktualisiert"),
    "es": ("Verificar edad", "He actualizado mi perfil"),
    "es-419": ("Verificar edad", "Ya actualicé mi perfil"),
    "it": ("Verifica età", "Ho aggiornato il mio profilo"),
    "hu": ("Korellenőrzés", "Frissítettem a profilomat"),
    "nl": ("Leeftijd verifiëren", "Ik heb mijn profiel bijgewerkt"),
    "pl": ("Zweryfikuj wiek", "Profil został zaktualizowany"),
    "pt-BR": ("Verificar idade", "Atualizei meu perfil"),
    "ro": ("Verifică vârsta", "Mi-am actualizat profilul"),
    "sv": ("Verifiera ålder", "Jag har uppdaterat min profil"),
    "vi": ("Xác minh độ tuổi", "Tôi đã cập nhật hồ sơ"),
    "tr": ("Yaşı Doğrula", "Profilimi güncelledim"),
    "cs": ("Ověřit věk", "Profil byl aktualizován"),
    "ru": ("Подтвердить возраст", "Профиль обновлён"),
    "uk": ("Підтвердити вік", "Профіль оновлено"),
    "th": ("ยืนยันอายุ", "ฉันอัปเดตโปรไฟล์แล้ว"),
    "zh-CN": ("验证年龄", "我已更新个人资料"),
    "zh-TW": ("驗證年齡", "我已更新個人檔案"),
    "ja": ("年齢を認証", "プロフィールを更新しました"),
    "ko": ("연령 인증", "프로필을 업데이트했습니다"),
    "fr": ("Vérifier l'âge", "J'ai mis à jour mon profil"),
    "ar": ("التحقق من العمر", "لقد قمت بتحديث ملفي الشخصي"),
    "id": ("Verifikasi Usia", "Saya sudah memperbarui profil saya"),
    "pt-PT": ("Verificar idade", "Atualizei o meu perfil"),
    "fil": ("Veripikahin ang Edad", "Na-update ko na ang aking profile"),
    "he": ("אימות גיל", "עדכנתי את הפרופיל שלי"),
    "fi": ("Vahvista ikä", "Olen päivittänyt profiilini"),
    "ms": ("Sahkan Umur", "Saya telah mengemas kini profil saya"),
    "sk": ("Overiť vek", "Profil bol aktualizovaný"),
    "hi": ("आयु सत्यापित करें", "मैंने अपनी प्रोफ़ाइल अपडेट कर ली है"),
    "el": ("Επαλήθευση ηλικίας", "Ενημέρωσα το προφίλ μου"),
    "da": ("Bekræft alder", "Jeg har opdateret min profil"),
    "nb": ("Bekreft alder", "Jeg har oppdatert profilen min"),
    "fa": ("تأیید سن", "پروفایل خود را به‌روزرسانی کردم"),
    "sr": ("Верификуј године", "Ажурирао/ла сам свој профил"),
    "hr": ("Potvrdi dob", "Ažurirao/la sam svoj profil"),
    "bn": ("বয়স যাচাই করুন", "আমি আমার প্রোফাইল আপডেট করেছি"),
    "bg": ("Потвърди възрастта", "Обнових профила си"),
    "ca": ("Verifica l'edat", "He actualitzat el meu perfil"),
}

def get_buttons(code) -> tuple:
    return _BUTTONS.get(code or DEFAULT_LANGUAGE, _BUTTONS[DEFAULT_LANGUAGE])

def codes_for_verify_label(label: str) -> list[str]:
    return [code for code, (verify, _) in _BUTTONS.items() if verify == label]

def localize(text: str, code) -> str:
    verify, bio = get_buttons(code)
    return text.replace("Age Verify", verify).replace("I've updated my profile", bio)

def get_start_text(code) -> tuple:
    heading, text = _START.get(code or DEFAULT_LANGUAGE, _START[DEFAULT_LANGUAGE])
    return heading, localize(text, code)

_BIO_PANEL = {
    "en": ("Verification for `{username}`", "VRCHAT BIO CHECK",
           "Add the following code to your VRChat bio:",
           "Once updated, click the button to complete verification."),
    "de": ("Verifizierung für `{username}`", "VRCHAT-BIO-PRÜFUNG",
           "Füge den folgenden Code zu deiner VRChat-Bio hinzu:",
           "Klicke danach auf den Button, um die Verifizierung abzuschließen."),
    "es": ("Verificación de `{username}`", "COMPROBACIÓN DE LA BIOGRAFÍA DE VRCHAT",
           "Añade el siguiente código a la biografía de tu VRChat:",
           "Cuando lo hayas actualizado, pulsa el botón para completar la verificación."),
    "es-419": ("Verificación de `{username}`", "COMPROBACIÓN DE LA BIOGRAFÍA DE VRCHAT",
               "Agrega el siguiente código a la biografía de tu VRChat:",
               "Una vez actualizada, haz clic en el botón para completar la verificación."),
    "it": ("Verifica per `{username}`", "CONTROLLO DELLA BIO VRCHAT",
           "Aggiungi il seguente codice alla bio del tuo profilo VRChat:",
           "Dopo l'aggiornamento, clicca sul pulsante per completare la verifica."),
    "hu": ("Hitelesítés – `{username}`", "VRCHAT-BIÓ ELLENŐRZÉSE",
           "Add hozzá a következő kódot a VRChat-biódhoz:",
           "Miután frissítetted, kattints a gombra a hitelesítés befejezéséhez."),
    "nl": ("Verificatie voor `{username}`", "VRCHAT-BIOCONTROLE",
           "Voeg de volgende code toe aan je VRChat-bio:",
           "Klik na het bijwerken op de knop om de verificatie te voltooien."),
    "pl": ("Weryfikacja dla `{username}`", "SPRAWDZANIE BIO VRCHAT",
           "Dodaj poniższy kod do opisu (bio) swojego profilu VRChat:",
           "Po zaktualizowaniu kliknij przycisk, aby dokończyć weryfikację."),
    "pt-BR": ("Verificação de `{username}`", "VERIFICAÇÃO DA BIO DO VRCHAT",
              "Adicione o código a seguir à bio do seu VRChat:",
              "Depois de atualizar, clique no botão para concluir a verificação."),
    "ro": ("Verificare pentru `{username}`", "VERIFICAREA BIO-ULUI VRCHAT",
           "Adaugă următorul cod în bio-ul tău VRChat:",
           "După actualizare, apasă butonul pentru a finaliza verificarea."),
    "sv": ("Verifiering för `{username}`", "KONTROLL AV VRCHAT-BIO",
           "Lägg till följande kod i din VRChat-bio:",
           "När du har uppdaterat klickar du på knappen för att slutföra verifieringen."),
    "vi": ("Xác minh cho `{username}`", "KIỂM TRA TIỂU SỬ VRCHAT",
           "Thêm mã sau vào tiểu sử (bio) VRChat của bạn:",
           "Sau khi cập nhật, hãy nhấn nút để hoàn tất xác minh."),
    "tr": ("`{username}` için Doğrulama", "VRCHAT BİYOGRAFİ KONTROLÜ",
           "Aşağıdaki kodu VRChat biyografine ekle:",
           "Güncelledikten sonra doğrulamayı tamamlamak için düğmeye tıkla."),
    "cs": ("Ověření pro `{username}`", "KONTROLA BIA VRCHAT",
           "Přidej do bia svého profilu ve VRChatu následující kód:",
           "Po aktualizaci dokonči ověření kliknutím na tlačítko."),
    "ru": ("Верификация для `{username}`", "ПРОВЕРКА ОПИСАНИЯ (BIO) VRCHAT",
           "Добавьте следующий код в описание (bio) вашего профиля VRChat:",
           "После обновления нажмите кнопку, чтобы завершить верификацию."),
    "uk": ("Верифікація для `{username}`", "ПЕРЕВІРКА ОПИСУ (BIO) VRCHAT",
           "Додайте наведений нижче код в опис (bio) вашого профілю VRChat:",
           "Після оновлення натисніть кнопку, щоб завершити верифікацію."),
    "th": ("การยืนยันสำหรับ `{username}`", "ตรวจสอบประวัติย่อ (BIO) VRCHAT",
           "เพิ่มรหัสต่อไปนี้ลงในประวัติย่อ (bio) ของ VRChat ของคุณ:",
           "เมื่ออัปเดตแล้ว ให้กดปุ่มเพื่อยืนยันให้เสร็จสมบูรณ์"),
    "zh-CN": ("为 `{username}` 验证", "VRCHAT 简介检查",
              "请将以下验证码添加到你的 VRChat 简介中：",
              "更新后，点击按钮完成验证。"),
    "zh-TW": ("為 `{username}` 驗證", "VRCHAT 個人簡介檢查",
              "請將以下驗證碼加入你的 VRChat 個人簡介：",
              "更新後，點擊按鈕完成驗證。"),
    "ja": ("`{username}` の認証", "VRCHAT 自己紹介確認",
           "次のコードを VRChat の自己紹介（bio）に追加してください：",
           "更新したら、ボタンを押して認証を完了します。"),
    "ko": ("`{username}` 인증", "VRCHAT 소개(BIO) 확인",
           "다음 코드를 VRChat 소개(bio)에 추가하세요:",
           "업데이트한 후 버튼을 눌러 인증을 완료하세요."),
    "fr": ("Vérification pour `{username}`", "VÉRIFICATION DE LA BIO VRCHAT",
           "Ajoutez le code suivant à votre bio VRChat :",
           "Une fois mis à jour, cliquez sur le bouton pour terminer la vérification."),
    "ar": ("التحقق من أجل `{username}`", "فحص السيرة الذاتية (BIO) في VRCHAT",
           "أضف الرمز التالي إلى السيرة الذاتية (bio) الخاصة بك في VRChat:",
           "بمجرد التحديث، انقر على الزر لإكمال التحقق."),
    "id": ("Verifikasi untuk `{username}`", "PEMERIKSAAN BIO VRCHAT",
           "Tambahkan kode berikut ke bio VRChat Anda:",
           "Setelah diperbarui, klik tombol untuk menyelesaikan verifikasi."),
    "pt-PT": ("Verificação de `{username}`", "VERIFICAÇÃO DA BIO DO VRCHAT",
              "Adicione o seguinte código à bio do seu VRChat:",
              "Assim que atualizar, clique no botão para concluir a verificação."),
    "fil": ("Pag-verify para sa `{username}`", "PAGSUSURI NG BIO SA VRCHAT",
           "Idagdag ang sumusunod na code sa iyong VRChat bio:",
           "Kapag na-update na, i-click ang button upang kumpletuhin ang pag-verify."),
    "he": ("אימות עבור `{username}`", "בדיקת ביו VRCHAT",
           "הוסף את הקוד הבא לביו (bio) של ה-VRChat שלך:",
           "לאחר העדכון, לחץ על הלחצן כדי להשלים את האימות."),
    "fi": ("Käyttäjän `{username}` vahvistus", "VRCHAT-BIOGRAFIAN TARKISTUS",
           "Lisää seuraava koodi VRChat-biografiaasi:",
           "Kun olet päivittänyt sen, napsauta painiketta suorittaaksesi vahvistuksen loppuun."),
    "ms": ("Pengesahan untuk `{username}`", "SEMAKAN BIO VRCHAT",
           "Tambah kod berikut ke bio VRChat anda:",
           "Setelah dikemas kini, klik butang untuk melengkapkan pengesahan."),
    "sk": ("Overenie pre `{username}`", "KONTROLA BIA VRCHAT",
           "Pridaj do bia svojho profilu vo VRChate nasledujúci kód:",
           "Po aktualizácii dokonči overenie kliknutím na tlačidlo."),
    "hi": ("`{username}` के लिए सत्यापन", "VRCHAT बायो जांच",
           "निम्नलिखित कोड को अपने VRChat बायो में जोड़ें:",
           "अपडेट करने के बाद, सत्यापन पूरा करने के लिए बटन पर क्लिक करें।"),
    "el": ("Επαλήθευση για `{username}`", "ΕΛΕΓΧΟΣ ΒΙΟΓΡΑΦΙΚΟΥ (BIO) VRCHAT",
           "Προσθέστε τον ακόλουθο κωδικό στο βιογραφικό (bio) του VRChat σας:",
           "Μόλις ενημερωθεί, κάντε κλικ στο κουμπί για να ολοκληρώσετε την επαλήθευση."),
    "da": ("Verifikation for `{username}`", "VRCHAT BIOTJEK",
           "Tilføj følgende kode til din VRChat-bio:",
           "Når du har opdateret, skal du klikke på knappen for at fuldføre verifikationen."),
    "nb": ("Verifisering for `{username}`", "VRCHAT BIOSJEKK",
           "Legg til følgende kode i din VRChat-bio:",
           "Når du har oppdatert, klikker du på knappen for å fullføre verifiseringen."),
    "fa": ("تأیید برای `{username}`", "بررسی بیو VRCHAT",
           "کد زیر را به بیو (bio) VRChat خود اضافه کنید:",
           "پس از به‌روزرسانی، روی دکمه کلیک کنید تا تأیید کامل شود."),
    "sr": ("Верификација за `{username}`", "ПРОВЕРА VRCHAT БИОА",
           "Додајте следећи код у свој VRChat био:",
           "Када ажурирате, кликните на дугме да бисте завршили верификацију."),
    "hr": ("Potvrđivanje za `{username}`", "PROVJERA VRCHAT BIA",
           "Dodajte sljedeći kod u svoj VRChat bio:",
           "Nakon što ažurirate, kliknite na gumb kako biste završili potvrđivanje."),
    "bn": ("`{username}`-এর জন্য যাচাইকরণ", "VRCHAT বায়ো পরীক্ষা",
           "আপনার VRChat বায়োতে নিম্নলিখিত কোডটি যোগ করুন:",
           "আপডেট করার পর, যাচাইকরণ সম্পন্ন করতে বোতামে ক্লিক করুন।"),
    "bg": ("Потвърждение за `{username}`", "ПРОВЕРКА НА VRCHAT БИОГРАФИЯТА",
           "Добавете следния код към вашата VRChat биография (bio):",
           "След като актуализирате, натиснете бутона, за да завършите потвърждението."),
    "ca": ("Verificació per a `{username}`", "COMPROVACIÓ DE LA BIOGRAFIA DE VRCHAT",
           "Afegeix el codi següent a la biografia del teu VRChat:",
           "Un cop actualitzat, clica al botó per completar la verificació."),
}

def get_bio_panel_text(code, username: str) -> tuple:
    title, subtitle, instruction, after = _BIO_PANEL.get(code or DEFAULT_LANGUAGE, _BIO_PANEL[DEFAULT_LANGUAGE])
    return title.replace("{username}", username), subtitle, instruction, after

_PANEL_SUBTITLE = {
    "en": "AGE VERIFICATION",
    "de": "ALTERSVERIFIZIERUNG",
    "es": "VERIFICACIÓN DE EDAD",
    "es-419": "VERIFICACIÓN DE EDAD",
    "it": "VERIFICA DELL'ETÀ",
    "hu": "KORELLENŐRZÉS",
    "nl": "LEEFTIJDSVERIFICATIE",
    "pl": "WERYFIKACJA WIEKU",
    "pt-BR": "VERIFICAÇÃO DE IDADE",
    "ro": "VERIFICAREA VÂRSTEI",
    "sv": "ÅLDERSVERIFIERING",
    "vi": "XÁC MINH ĐỘ TUỔI",
    "tr": "YAŞ DOĞRULAMA",
    "cs": "OVĚŘENÍ VĚKU",
    "ru": "ПОДТВЕРЖДЕНИЕ ВОЗРАСТА",
    "uk": "ПІДТВЕРДЖЕННЯ ВІКУ",
    "th": "การยืนยันอายุ",
    "zh-CN": "年龄验证",
    "zh-TW": "年齡驗證",
    "ja": "年齢確認",
    "ko": "연령 인증",
    "fr": "VÉRIFICATION D'ÂGE",
    "ar": "التحقق من العمر",
    "id": "VERIFIKASI USIA",
    "pt-PT": "VERIFICAÇÃO DE IDADE",
    "fil": "PAG-VERIFY NG EDAD",
    "he": "אימות גיל",
    "fi": "IÄN VAHVISTUS",
    "ms": "PENGESAHAN UMUR",
    "sk": "OVERENIE VEKU",
    "hi": "आयु सत्यापन",
    "el": "ΕΠΑΛΗΘΕΥΣΗ ΗΛΙΚΙΑΣ",
    "da": "ALDERSVERIFIKATION",
    "nb": "ALDERSVERIFISERING",
    "fa": "تأیید سن",
    "sr": "ВЕРИФИКАЦИЈА ГОДИНА",
    "hr": "POTVRĐIVANJE DOBI",
    "bn": "বয়স যাচাইকরণ",
    "bg": "ПОТВЪРЖДЕНИЕ НА ВЪЗРАСТТА",
    "ca": "VERIFICACIÓ D'EDAT",
}

def get_panel_subtitle(code) -> str:
    return "O-SAVS · " + _PANEL_SUBTITLE.get(code or DEFAULT_LANGUAGE, _PANEL_SUBTITLE[DEFAULT_LANGUAGE])

_WIZARD_KEYS = (
    "title", "subtitle", "intro", "log_created",
    "h_language", "h_verified", "h_required", "h_channel", "h_prefix",
    "not_selected", "none_optional",
    "ph_language", "ph_verified", "ph_required", "ph_channel",
    "btn_clear", "btn_prefix", "btn_finish",
    "finish", "footer_ready", "footer_not_ready",
)

_WIZARD = {
    "en": ("Interactive Setup", "SERVER CONFIGURATION", "Configure your server settings using the components below.", "Log Channel Created",
           "Default Server Language (Optional)", "Verified Role (Required)", "Required Pre-Verification Role (Optional)", "Verification Panel Channel (Required)", "Code Prefix (Optional)",
           "Not selected", "None (Optional)",
           "Choose Default Server Language...", "Choose Verified Role...", "Choose Required Role to Verify...", "Choose Verification Channel...",
           "Clear Pre-Role", "Set Custom Prefix", "Complete Setup",
           "Finish", "All required settings configured! Click '{button}' to finalize.", "Please select a verified role and verification channel to proceed."),
    "de": ("Interaktive Einrichtung", "SERVERKONFIGURATION", "Konfiguriere die Servereinstellungen mit den Komponenten unten.", "Log-Kanal erstellt",
           "Standardsprache des Servers (Optional)", "Verifizierte Rolle (Erforderlich)", "Erforderliche Vorab-Rolle (Optional)", "Kanal für das Verifizierungs-Panel (Erforderlich)", "Code-Präfix (Optional)",
           "Nicht ausgewählt", "Keine (Optional)",
           "Standardsprache des Servers wählen...", "Verifizierte Rolle wählen...", "Erforderliche Rolle zur Verifizierung wählen...", "Verifizierungskanal wählen...",
           "Vorab-Rolle entfernen", "Eigenes Präfix festlegen", "Einrichtung abschließen",
           "Abschluss", "Alle erforderlichen Einstellungen sind konfiguriert! Klicke auf „{button}“, um fertigzustellen.", "Wähle eine verifizierte Rolle und einen Verifizierungskanal, um fortzufahren."),
    "es": ("Configuración interactiva", "CONFIGURACIÓN DEL SERVIDOR", "Configura los ajustes de tu servidor con los componentes de abajo.", "Canal de registros creado",
           "Idioma predeterminado del servidor (Opcional)", "Rol de verificado (Obligatorio)", "Rol previo requerido para verificar (Opcional)", "Canal del panel de verificación (Obligatorio)", "Prefijo del código (Opcional)",
           "Sin seleccionar", "Ninguno (Opcional)",
           "Elige el idioma predeterminado del servidor...", "Elige el rol de verificado...", "Elige el rol requerido para verificar...", "Elige el canal de verificación...",
           "Quitar rol previo", "Establecer prefijo personalizado", "Completar configuración",
           "Finalizar", "¡Todos los ajustes obligatorios están configurados! Pulsa «{button}» para finalizar.", "Selecciona un rol de verificado y un canal de verificación para continuar."),
    "es-419": ("Configuración interactiva", "CONFIGURACIÓN DEL SERVIDOR", "Configura los ajustes de tu servidor con los componentes de abajo.", "Canal de registros creado",
                "Idioma predeterminado del servidor (Opcional)", "Rol de verificado (Obligatorio)", "Rol previo requerido para verificarse (Opcional)", "Canal del panel de verificación (Obligatorio)", "Prefijo del código (Opcional)",
                "Sin seleccionar", "Ninguno (Opcional)",
                "Selecciona el idioma predeterminado del servidor...", "Selecciona el rol de verificado...", "Selecciona el rol requerido para verificarse...", "Selecciona el canal de verificación...",
                "Quitar rol previo", "Establecer prefijo personalizado", "Completar configuración",
                "Finalizar", "¡Todos los ajustes obligatorios están configurados! Haz clic en «{button}» para finalizar.", "Selecciona un rol de verificado y un canal de verificación para continuar."),
    "it": ("Configurazione guidata", "CONFIGURAZIONE DEL SERVER", "Configura le impostazioni del server usando i componenti qui sotto.", "Canale dei log creato",
           "Lingua predefinita del server (Facoltativo)", "Ruolo verificato (Obbligatorio)", "Ruolo richiesto prima della verifica (Facoltativo)", "Canale del pannello di verifica (Obbligatorio)", "Prefisso del codice (Facoltativo)",
           "Non selezionato", "Nessuno (Facoltativo)",
           "Scegli la lingua predefinita del server...", "Scegli il ruolo verificato...", "Scegli il ruolo richiesto per verificarsi...", "Scegli il canale di verifica...",
           "Rimuovi ruolo richiesto", "Imposta prefisso personalizzato", "Completa configurazione",
           "Fine", "Tutte le impostazioni obbligatorie sono configurate! Clicca su «{button}» per terminare.", "Seleziona un ruolo verificato e un canale di verifica per procedere."),
    "hu": ("Interaktív beállítás", "SZERVERKONFIGURÁCIÓ", "Állítsd be a szervered az alábbi elemekkel.", "Naplócsatorna létrehozva",
           "A szerver alapértelmezett nyelve (Opcionális)", "Hitelesített szerepkör (Kötelező)", "Hitelesítéshez szükséges előzetes szerepkör (Opcionális)", "Hitelesítési panel csatornája (Kötelező)", "Kód előtagja (Opcionális)",
           "Nincs kiválasztva", "Nincs (Opcionális)",
           "Válaszd ki a szerver alapértelmezett nyelvét...", "Válaszd ki a hitelesített szerepkört...", "Válaszd ki a hitelesítéshez szükséges szerepkört...", "Válaszd ki a hitelesítési csatornát...",
           "Előzetes szerepkör törlése", "Egyéni előtag megadása", "Beállítás befejezése",
           "Befejezés", "Minden kötelező beállítás megvan! A véglegesítéshez kattints a(z) „{button}” gombra.", "A folytatáshoz válassz egy hitelesített szerepkört és egy hitelesítési csatornát."),
    "nl": ("Interactieve installatie", "SERVERCONFIGURATIE", "Configureer je serverinstellingen met de onderstaande onderdelen.", "Logkanaal aangemaakt",
           "Standaardtaal van de server (Optioneel)", "Geverifieerde rol (Vereist)", "Vereiste rol vóór verificatie (Optioneel)", "Kanaal voor het verificatiepaneel (Vereist)", "Codeprefix (Optioneel)",
           "Niet geselecteerd", "Geen (Optioneel)",
           "Kies de standaardtaal van de server...", "Kies de geverifieerde rol...", "Kies de vereiste rol om te verifiëren...", "Kies het verificatiekanaal...",
           "Voorrol wissen", "Eigen prefix instellen", "Installatie voltooien",
           "Afronden", "Alle vereiste instellingen zijn geconfigureerd! Klik op ‘{button}’ om af te ronden.", "Selecteer een geverifieerde rol en een verificatiekanaal om verder te gaan."),
    "pl": ("Interaktywna konfiguracja", "KONFIGURACJA SERWERA", "Skonfiguruj ustawienia serwera za pomocą poniższych elementów.", "Utworzono kanał logów",
           "Domyślny język serwera (Opcjonalne)", "Rola zweryfikowanego (Wymagane)", "Rola wymagana przed weryfikacją (Opcjonalne)", "Kanał panelu weryfikacji (Wymagane)", "Prefiks kodu (Opcjonalne)",
           "Nie wybrano", "Brak (Opcjonalne)",
           "Wybierz domyślny język serwera...", "Wybierz rolę zweryfikowanego...", "Wybierz rolę wymaganą do weryfikacji...", "Wybierz kanał weryfikacji...",
           "Usuń rolę wstępną", "Ustaw własny prefiks", "Zakończ konfigurację",
           "Zakończenie", "Wszystkie wymagane ustawienia skonfigurowane! Kliknij „{button}”, aby zakończyć.", "Wybierz rolę zweryfikowanego i kanał weryfikacji, aby kontynuować."),
    "pt-BR": ("Configuração interativa", "CONFIGURAÇÃO DO SERVIDOR", "Configure as opções do seu servidor usando os componentes abaixo.", "Canal de logs criado",
              "Idioma padrão do servidor (Opcional)", "Cargo de verificado (Obrigatório)", "Cargo prévio necessário para verificar (Opcional)", "Canal do painel de verificação (Obrigatório)", "Prefixo do código (Opcional)",
              "Não selecionado", "Nenhum (Opcional)",
              "Escolha o idioma padrão do servidor...", "Escolha o cargo de verificado...", "Escolha o cargo necessário para verificar...", "Escolha o canal de verificação...",
              "Limpar cargo prévio", "Definir prefixo personalizado", "Concluir configuração",
              "Finalizar", "Todas as configurações obrigatórias foram feitas! Clique em “{button}” para finalizar.", "Selecione um cargo de verificado e um canal de verificação para continuar."),
    "ro": ("Configurare interactivă", "CONFIGURAREA SERVERULUI", "Configurează setările serverului folosind componentele de mai jos.", "Canalul de loguri a fost creat",
           "Limba implicită a serverului (Opțional)", "Rol verificat (Obligatoriu)", "Rol necesar înainte de verificare (Opțional)", "Canalul panoului de verificare (Obligatoriu)", "Prefixul codului (Opțional)",
           "Neselectat", "Niciunul (Opțional)",
           "Alege limba implicită a serverului...", "Alege rolul verificat...", "Alege rolul necesar pentru verificare...", "Alege canalul de verificare...",
           "Elimină rolul necesar", "Setează un prefix personalizat", "Finalizează configurarea",
           "Finalizare", "Toate setările obligatorii sunt configurate! Apasă „{button}” pentru a finaliza.", "Selectează un rol verificat și un canal de verificare pentru a continua."),
    "sv": ("Interaktiv installation", "SERVERKONFIGURATION", "Konfigurera serverns inställningar med komponenterna nedan.", "Loggkanal skapad",
           "Serverns standardspråk (Valfritt)", "Verifierad roll (Obligatoriskt)", "Roll som krävs före verifiering (Valfritt)", "Kanal för verifieringspanelen (Obligatoriskt)", "Kodprefix (Valfritt)",
           "Inte vald", "Ingen (Valfritt)",
           "Välj serverns standardspråk...", "Välj verifierad roll...", "Välj roll som krävs för verifiering...", "Välj verifieringskanal...",
           "Rensa förhandsroll", "Ange eget prefix", "Slutför installationen",
           "Slutför", "Alla obligatoriska inställningar är klara! Klicka på ”{button}” för att slutföra.", "Välj en verifierad roll och en verifieringskanal för att fortsätta."),
    "vi": ("Thiết lập tương tác", "CẤU HÌNH MÁY CHỦ", "Cấu hình máy chủ của bạn bằng các thành phần bên dưới.", "Đã tạo kênh nhật ký",
           "Ngôn ngữ mặc định của máy chủ (Tùy chọn)", "Vai trò đã xác minh (Bắt buộc)", "Vai trò bắt buộc trước khi xác minh (Tùy chọn)", "Kênh bảng xác minh (Bắt buộc)", "Tiền tố mã (Tùy chọn)",
           "Chưa chọn", "Không có (Tùy chọn)",
           "Chọn ngôn ngữ mặc định của máy chủ...", "Chọn vai trò đã xác minh...", "Chọn vai trò bắt buộc để xác minh...", "Chọn kênh xác minh...",
           "Xóa vai trò bắt buộc", "Đặt tiền tố tùy chỉnh", "Hoàn tất thiết lập",
           "Hoàn tất", "Đã cấu hình xong mọi mục bắt buộc! Nhấn “{button}” để hoàn tất.", "Hãy chọn vai trò đã xác minh và kênh xác minh để tiếp tục."),
    "tr": ("Etkileşimli Kurulum", "SUNUCU YAPILANDIRMASI", "Aşağıdaki bileşenleri kullanarak sunucu ayarlarını yapılandır.", "Kayıt kanalı oluşturuldu",
           "Varsayılan Sunucu Dili (İsteğe bağlı)", "Doğrulanmış Rol (Zorunlu)", "Doğrulama Öncesi Gerekli Rol (İsteğe bağlı)", "Doğrulama Paneli Kanalı (Zorunlu)", "Kod Öneki (İsteğe bağlı)",
           "Seçilmedi", "Yok (İsteğe bağlı)",
           "Varsayılan sunucu dilini seç...", "Doğrulanmış rolü seç...", "Doğrulama için gerekli rolü seç...", "Doğrulama kanalını seç...",
           "Ön rolü temizle", "Özel önek belirle", "Kurulumu tamamla",
           "Bitir", "Tüm gerekli ayarlar yapıldı! Tamamlamak için “{button}” düğmesine tıkla.", "Devam etmek için bir doğrulanmış rol ve bir doğrulama kanalı seç."),
    "cs": ("Interaktivní nastavení", "KONFIGURACE SERVERU", "Nastav server pomocí komponent níže.", "Kanál pro logy vytvořen",
           "Výchozí jazyk serveru (Volitelné)", "Ověřená role (Povinné)", "Role vyžadovaná před ověřením (Volitelné)", "Kanál ověřovacího panelu (Povinné)", "Předpona kódu (Volitelné)",
           "Nevybráno", "Žádná (Volitelné)",
           "Vyber výchozí jazyk serveru...", "Vyber ověřenou roli...", "Vyber roli vyžadovanou k ověření...", "Vyber ověřovací kanál...",
           "Odebrat vyžadovanou roli", "Nastavit vlastní předponu", "Dokončit nastavení",
           "Dokončení", "Všechna povinná nastavení jsou hotová! Dokonči kliknutím na „{button}“.", "Pro pokračování vyber ověřenou roli a ověřovací kanál."),
    "ru": ("Интерактивная настройка", "КОНФИГУРАЦИЯ СЕРВЕРА", "Настройте сервер с помощью компонентов ниже.", "Канал логов создан",
           "Язык сервера по умолчанию (Необязательно)", "Роль верифицированного (Обязательно)", "Роль, необходимая перед верификацией (Необязательно)", "Канал панели верификации (Обязательно)", "Префикс кода (Необязательно)",
           "Не выбрано", "Нет (Необязательно)",
           "Выберите язык сервера по умолчанию...", "Выберите роль верифицированного...", "Выберите роль, необходимую для верификации...", "Выберите канал верификации...",
           "Убрать обязательную роль", "Задать свой префикс", "Завершить настройку",
           "Завершение", "Все обязательные параметры настроены! Нажмите «{button}», чтобы завершить.", "Выберите роль верифицированного и канал верификации, чтобы продолжить."),
    "uk": ("Інтерактивне налаштування", "КОНФІГУРАЦІЯ СЕРВЕРА", "Налаштуйте сервер за допомогою компонентів нижче.", "Канал логів створено",
           "Мова сервера за замовчуванням (Необов’язково)", "Роль верифікованого (Обов’язково)", "Роль, потрібна перед верифікацією (Необов’язково)", "Канал панелі верифікації (Обов’язково)", "Префікс коду (Необов’язково)",
           "Не вибрано", "Немає (Необов’язково)",
           "Виберіть мову сервера за замовчуванням...", "Виберіть роль верифікованого...", "Виберіть роль, потрібну для верифікації...", "Виберіть канал верифікації...",
           "Прибрати обов’язкову роль", "Задати власний префікс", "Завершити налаштування",
           "Завершення", "Усі обов’язкові параметри налаштовано! Натисніть «{button}», щоб завершити.", "Виберіть роль верифікованого та канал верифікації, щоб продовжити."),
    "th": ("การตั้งค่าแบบโต้ตอบ", "การกำหนดค่าเซิร์ฟเวอร์", "กำหนดค่าเซิร์ฟเวอร์ของคุณด้วยส่วนประกอบด้านล่าง", "สร้างช่องบันทึกแล้ว",
           "ภาษาเริ่มต้นของเซิร์ฟเวอร์ (ไม่บังคับ)", "ยศที่ยืนยันแล้ว (จำเป็น)", "ยศที่ต้องมีก่อนยืนยัน (ไม่บังคับ)", "ช่องสำหรับแผงยืนยัน (จำเป็น)", "คำนำหน้ารหัส (ไม่บังคับ)",
           "ยังไม่ได้เลือก", "ไม่มี (ไม่บังคับ)",
           "เลือกภาษาเริ่มต้นของเซิร์ฟเวอร์...", "เลือกยศที่ยืนยันแล้ว...", "เลือกยศที่ต้องมีเพื่อยืนยัน...", "เลือกช่องยืนยัน...",
           "ล้างยศก่อนหน้า", "ตั้งคำนำหน้าเอง", "ตั้งค่าเสร็จสิ้น",
           "เสร็จสิ้น", "ตั้งค่าที่จำเป็นครบแล้ว! กด “{button}” เพื่อเสร็จสิ้น", "เลือกยศที่ยืนยันแล้วและช่องยืนยันเพื่อดำเนินการต่อ"),
    "zh-CN": ("交互式设置", "服务器配置", "使用下方的组件配置你的服务器设置。", "已创建日志频道",
              "服务器默认语言（可选）", "已验证身份组（必填）", "验证前所需身份组（可选）", "验证面板频道（必填）", "验证码前缀（可选）",
              "未选择", "无（可选）",
              "选择服务器默认语言...", "选择已验证身份组...", "选择验证所需的身份组...", "选择验证频道...",
              "清除前置身份组", "设置自定义前缀", "完成设置",
              "完成", "所有必填设置均已配置！点击“{button}”完成。", "请选择已验证身份组和验证频道以继续。"),
    "zh-TW": ("互動式設定", "伺服器設定", "使用下方的元件設定你的伺服器。", "已建立記錄頻道",
              "伺服器預設語言（選填）", "已驗證身分組（必填）", "驗證前所需身分組（選填）", "驗證面板頻道（必填）", "驗證碼前綴（選填）",
              "未選擇", "無（選填）",
              "選擇伺服器預設語言...", "選擇已驗證身分組...", "選擇驗證所需的身分組...", "選擇驗證頻道...",
              "清除前置身分組", "設定自訂前綴", "完成設定",
              "完成", "所有必填設定皆已完成！點擊「{button}」以完成。", "請選擇已驗證身分組與驗證頻道以繼續。"),
    "ja": ("対話式セットアップ", "サーバー設定", "下のコンポーネントでサーバーを設定してください。", "ログチャンネルを作成しました",
           "サーバーのデフォルト言語（任意）", "認証済みロール（必須）", "認証前に必要なロール（任意）", "認証パネルのチャンネル（必須）", "コードのプレフィックス（任意）",
           "未選択", "なし（任意）",
           "サーバーのデフォルト言語を選択...", "認証済みロールを選択...", "認証に必要なロールを選択...", "認証チャンネルを選択...",
           "事前ロールを解除", "プレフィックスを設定", "セットアップを完了",
           "完了", "必須設定はすべて完了しました！「{button}」を押して確定してください。", "続行するには、認証済みロールと認証チャンネルを選択してください。"),
    "ko": ("대화형 설정", "서버 구성", "아래 구성 요소로 서버 설정을 구성하세요.", "로그 채널 생성됨",
           "서버 기본 언어 (선택)", "인증 완료 역할 (필수)", "인증 전 필요한 역할 (선택)", "인증 패널 채널 (필수)", "코드 접두사 (선택)",
           "선택 안 됨", "없음 (선택)",
           "서버 기본 언어 선택...", "인증 완료 역할 선택...", "인증에 필요한 역할 선택...", "인증 채널 선택...",
           "사전 역할 해제", "사용자 지정 접두사 설정", "설정 완료",
           "완료", "필수 설정이 모두 완료되었습니다! '{button}'을(를) 눌러 마무리하세요.", "계속하려면 인증 완료 역할과 인증 채널을 선택하세요."),
    "fr": ("Configuration interactive", "CONFIGURATION DU SERVEUR", "Configurez les paramètres de votre serveur à l'aide des composants ci-dessous.", "Canal de journalisation créé",
           "Langue par défaut du serveur (Optionnel)", "Rôle vérifié (Requis)", "Rôle pré-requis pour la vérification (Optionnel)", "Canal du panneau de vérification (Requis)", "Préfixe du code (Optionnel)",
           "Non sélectionné", "Aucun (Optionnel)",
           "Choisir la langue par défaut du serveur...", "Choisir le rôle vérifié...", "Choisir le rôle requis pour se vérifier...", "Choisir le canal de vérification...",
           "Effacer le rôle pré-requis", "Définir un préfixe personnalisé", "Terminer la configuration",
           "Terminer", "Tous les paramètres requis sont configurés ! Cliquez sur « {button} » pour finaliser.", "Veuillez sélectionner un rôle vérifié et un canal de vérification pour continuer."),
    "ar": ("الإعداد التفاعلي", "إعدادات الخادم", "قم بتكوين إعدادات خادمك باستخدام المكونات أدناه.", "تم إنشاء قناة السجل",
           "لغة الخادم الافتراضية (اختياري)", "الدور المُتحقق منه (مطلوب)", "الدور المطلوب قبل التحقق (اختياري)", "قناة لوحة التحقق (مطلوب)", "بادئة الرمز (اختياري)",
           "لم يتم التحديد", "لا يوجد (اختياري)",
           "اختر لغة الخادم الافتراضية...", "اختر الدور المُتحقق منه...", "اختر الدور المطلوب للتحقق...", "اختر قناة التحقق...",
           "إزالة الدور السابق", "تعيين بادئة مخصصة", "إكمال الإعداد",
           "إنهاء", "تم تكوين جميع الإعدادات المطلوبة! انقر على '{button}' للإنهاء.", "يرجى تحديد دور متحقق منه وقناة تحقق للمتابعة."),
    "id": ("Pengaturan Interaktif", "KONFIGURASI SERVER", "Konfigurasikan pengaturan server Anda menggunakan komponen di bawah.", "Kanal Log Dibuat",
           "Bahasa Default Server (Opsional)", "Peran Terverifikasi (Wajib)", "Peran Pra-Verifikasi yang Diperlukan (Opsional)", "Kanal Panel Verifikasi (Wajib)", "Prefiks Kode (Opsional)",
           "Belum dipilih", "Tidak ada (Opsional)",
           "Pilih Bahasa Default Server...", "Pilih Peran Terverifikasi...", "Pilih Peran yang Diperlukan untuk Verifikasi...", "Kanal Verifikasi...",
           "Hapus Peran Pra", "Atur Prefiks Kustom", "Selesaikan Pengaturan",
           "Selesai", "Semua pengaturan wajib telah dikonfigurasi! Klik '{button}' untuk menyelesaikan.", "Silakan pilih peran terverifikasi dan kanal verifikasi untuk melanjutkan."),
    "pt-PT": ("Configuração interativa", "CONFIGURAÇÃO DO SERVIDOR", "Configure as definições do seu servidor utilizando os componentes abaixo.", "Canal de registos criado",
              "Idioma predefinido do servidor (Opcional)", "Cargo verificado (Obrigatório)", "Cargo pré-requisito para verificação (Opcional)", "Canal do painel de verificação (Obrigatório)", "Prefixo do código (Opcional)",
              "Não selecionado", "Nenhum (Opcional)",
              "Escolher idioma predefinido do servidor...", "Escolher cargo verificado...", "Escolher cargo necessário para verificar...", "Escolher canal de verificação...",
              "Limpar cargo prévio", "Definir prefixo personalizado", "Concluir configuração",
              "Concluir", "Todas as definições obrigatórias configuradas! Clique em '{button}' para finalizar.", "Selecione um cargo verificado e um canal de verificação para prosseguir."),
    "fil": ("Interactive Setup", "SERVER CONFIGURATION", "I-configure ang mga setting ng iyong server gamit ang mga component sa ibaba.", "Nagawang Log Channel",
           "Default na Wika ng Server (Opsyonal)", "Verified Role (Kailangan)", "Kailangang Pre-Verification Role (Opsyonal)", "Verification Panel Channel (Kailangan)", "Code Prefix (Opsyonal)",
           "Hindi napili", "Wala (Opsyonal)",
           "Pumili ng Default na Wika ng Server...", "Pumili ng Verified Role...", "Pumili ng Kailangang Role para Mag-verify...", "Pumili ng Verification Channel...",
           "I-clear ang Pre-Role", "Magtakda ng Custom Prefix", "Kumpletuhin ang Setup",
           "Tapusin", "Na-configure na ang lahat ng kailangang setting! I-click ang '{button}' para tapusin.", "Mangyaring pumili ng verified role at verification channel para magpatuloy."),
    "he": ("הגדרה אינטראקטיבית", "הגדרות שרת", "הגדר את הגדרות השרת שלך באמצעות הרכיבים שלהלן.", "ערוץ לוגים נוצר",
           "שפת ברירת המחדל של השרת (אופציונלי)", "תפקיד מאומת (חובה)", "תפקיד נדרש טרם אימות (אופציונלי)", "ערוץ פאנל אימות (חובה)", "קידומת קוד (אופציונלי)",
           "לא נבחר", "ללא (אופציונלי)",
           "בחר שפת ברירת מחדל לשרת...", "בחר תפקיד מאומת...", "בחר תפקיד נדרש לאימות...", "בחר ערוץ אימות...",
           "נקה תפקיד מקדים", "הגדר קידומת מותאמת אישית", "השלם הגדרה",
           "סיום", "כל ההגדרות הנדרשות הוגדרו! לחץ על '{button}' לסיום.", "אנא בחר תפקיד מאומת וערוץ אימות כדי להמשיך."),
    "fi": ("Interaktiivinen asennus", "PALVELIMEN ASETUKSET", "Määritä palvelimesi asetukset alla olevien komponenttien avulla.", "Loki-kanava luotu",
           "Palvelimen oletuskieli (Valinnainen)", "Vahvistettu rooli (Pakollinen)", "Vaadittu esivahvistusrooli (Valinnainen)", "Vahvistuspaneelin kanava (Pakollinen)", "Koodin etuliite (Valinnainen)",
           "Ei valittu", "Ei mitään (Valinnainen)",
           "Valitse palvelimen oletuskieli...", "Valitse vahvistettu rooli...", "Valitse vahvistusta varten vaadittu rooli...", "Valitse vahvistuskanava...",
           "Tyhjennä esirooli", "Aseta mukautettu etuliite", "Viimeistele asennus",
           "Valmis", "Kaikki pakolliset asetukset määritetty! Napsauta '{button}' viimeistelläksesi.", "Valitse vahvistettu rooli ja vahvistuskanava jatkaaksesi."),
    "ms": ("Pemasangan Interaktif", "KONFIGURASI PELAYAN", "Konfigurasikan tetapan pelayan anda menggunakan komponen di bawah.", "Saluran Log Dicipta",
           "Bahasa Lalai Pelayan (Pilihan)", "Peranan Disahkan (Wajib)", "Peranan Pra-Pengesahan Diperlukan (Pilihan)", "Saluran Panel Pengesahan (Wajib)", "Awalan Kod (Pilihan)",
           "Tidak dipilih", "Tiada (Pilihan)",
           "Pilih Bahasa Lalai Pelayan...", "Pilih Peran Disahkan...", "Pilih Peranan Diperlukan untuk Disahkan...", "Pilih Saluran Pengesahan...",
           "Kosongkan Pra-Peranan", "Tetapkan Awalan Tersuai", "Selesaikan Pemasangan",
           "Selesai", "Semua tetapan wajib telah dikonfigurasikan! Klik '{button}' untuk memuktamadkan.", "Sila pilih peranan yang disahkan dan saluran pengesahan untuk meneruskan."),
    "sk": ("Interaktívne nastavenie", "KONFIGURÁCIA SERVERA", "Nakonfigurujte nastavenia servera pomocou komponentov nižšie.", "Kanál denníka vytvorený",
           "Predvolený jazyk servera (Voliteľné)", "Overená rola (Povinné)", "Požadovaná predbežná rola (Voliteľné)", "Kanál overovacieho panela (Povinné)", "Predpona kódu (Voliteľné)",
           "Nevybrané", "Žiadne (Voliteľné)",
           "Vyberte predvolený jazyk servera...", "Vyberte overenú rolu...", "Vyberte požadovanú rolu na overenie...", "Vyberte overovací kanál...",
           "Vymazať predbežnú rolu", "Nastaviť vlastnú predponu", "Dokončiť nastavenie",
           "Dokončiť", "Všetky povinné nastavenia sú nakonfigurované! Kliknutím na '{button}' dokončíte.", "Pre pokračovanie vyberte overenú rolu a overovací kanál."),
    "hi": ("इंटरैक्टिव सेटअप", "सर्वर कॉन्फ़िगरेशन", "नीचे दिए गए घटकों का उपयोग करके अपनी सर्वर सेटिंग्स कॉन्फ़िगर करें।", "लॉग चैनल बनाया गया",
           "डिफ़ॉल्ट सर्वर भाषा (वैकल्पिक)", "सत्यापित भूमिका (आवश्यक)", "आवश्यक पूर्व-सत्यापन भूमिका (वैकल्पिक)", "सत्यापन पैनल चैनल (आवश्यक)", "कोड उपसर्ग (वैकल्पिक)",
           "चयनित नहीं", "कोई नहीं (वैकल्पिक)",
           "डिफ़ॉल्ट सर्वर भाषा चुनें...", "सत्यापित भूमिका चुनें...", "सत्यापित करने के लिए आवश्यक भूमिका चुनें...", "सत्यापन चैनल चुनें...",
           "पूर्व-भूमिका साफ़ करें", "कस्टम उपसर्ग सेट करें", "सेटअप पूरा करें",
           "समाप्त", "सभी आवश्यक सेटिंग्स कॉन्फ़िगर की गईं! अंतिम रूप देने के लिए '{button}' पर क्लिक करें।", "आगे बढ़ने के लिए कृपया एक सत्यापित भूमिका और सत्यापन चैनल चुनें।"),
    "el": ("Διαδραστική εγκατάσταση", "ΔΙΑΜΟΡΦΩΣΗ ΔΙΑΚΟΜΙΣΤΗ", "Διαμορφώστε τις ρυθμίσεις του διακομιστή σας χρησιμοποιώντας τα παρακάτω στοιχεία.", "Δημιουργήθηκε κανάλι καταγραφής",
           "Προεπιλεγμένη γλώσσα διακομιστή (Προαιρετικό)", "Επαληθευμένος ρόλος (Υποχρεωτικό)", "Απαιτούμενος ρόλος προ-επαλήθευσης (Προαιρετικό)", "Κανάλι πίνακα επαλήθευσης (Υποχρεωτικό)", "Πρόθεμα κωδικού (Προαιρετικό)",
           "Δεν έχει επιλεγεί", "Κανένα (Προαιρετικό)",
           "Επιλέξτε προεπιλεγμένη γλώσσα διακομιστή...", "Επιλέξτε επαληθευμένο ρόλο...", "Επιλέξτε απαιτούμενο ρόλο για επαλήθευση...", "Επιλέξτε κανάλι επαλήθευσης...",
           "Καθαρισμός προ-ρόλου", "Ορισμός προσαρμοσμένου προθέματος", "Ολοκλήρωση εγκατάστασης",
           "Τέλος", "Όλες οι υποχρεωτικές ρυθμίσεις διαμορφώθηκαν! Kάντε κλικ στο '{button}' για οριστικοποίηση.", "Παρακαλώ επιλέξτε έναν επαληθευμένο ρόλο και ένα κανάλι επαλήθευσης για να προχωρήσετε."),
    "da": ("Interaktiv opsætning", "SERVERKONFIGURATION", "Konfigurer dine serverindstillinger ved hjælp af komponenterne nedenfor.", "Logkanal oprettet",
           "Standard serversprog (Valgfrit)", "Verifieret rolle (Obligatorisk)", "Krævet for-verifikationsrolle (Valgfrit)", "Verifikationspanelkanal (Obligatorisk)", "Kodepræfiks (Valgfrit)",
           "Ikke valgt", "Ingen (Valgfrit)",
           "Vælg standard serversprog...", "Vælg verifikationsrolle...", "Vælg krævet rolle til verifikation...", "Vælg verifikationskanal...",
           "Ryd for-rolle", "Indstil brugerdefineret præfiks", "Fuldfør opsætning",
           "Færdig", "Alle obligatoriske indstillinger er konfigureret! Klik på '{button}' for at afslutte.", "Vælg venligst en verifikationsrolle og en verifikationskanal for at fortsætte."),
    "nb": ("Interaktivt oppsett", "SERVERKONFIGURASJON", "Konfigurer serverinnstillingene dine ved hjelp av komponentene nedenfor.", "Loggkanal opprettet",
           "Standardspråk for server (Valgfritt)", "Verifisert rolle (Obligatorisk)", "Krevet for-verifiseringsrolle (Valgfritt)", "Verifiseringspanelkanal (Obligatorisk)", "Kodeprefiks (Valgfritt)",
           "Ikke valgt", "Ingen (Valgfritt)",
           "Velg standardspråk for server...", "Velg verifisert rolle...", "Velg krevet rolle for å verifisere...", "Velg verifiseringskanal...",
           "Tøm for-rolle", "Sett egendefinert prefiks", "Fullfør oppsett",
           "Ferdig", "Alle obligatoriske innstillinger er konfigurert! Klikk på '{button}' for å fullføre.", "Vennligst velg en verifisert rolle og en verifiseringskanal for å fortsette."),
    "fa": ("راه‌اندازی تعاملی", "پیکربندی سرور", "تنظیمات سرور خود را با استفاده از اجزای زیر پیکربندی کنید.", "کانال گزارش ایجاد شد",
           "زبان پیش‌فرض سرور (اختیاری)", "نقش تأییدشده (اجباری)", "نقش مورد نیاز پیش از تأیید (اختیاری)", "کانال پنل تأیید (اجباری)", "پیشوند کد (اختیاری)",
           "انتخاب‌نشده", "هیچ‌کدام (اختیاری)",
           "انتخاب زبان پیش‌فرض سرور...", "انتخاب نقش تأییدشده...", "انتخاب نقش مورد نیاز برای تأیید...", "انتخاب کانال تأیید...",
           "پاک کردن نقش قبلی", "تنظیم پیشوند سفارشی", "تکمیل راه‌اندازی",
           "پایان", "تمام تنظیمات اجباری پیکربندی شد! روی '{button}' کلیک کنید تا نهایی شود.", "لطفاً برای ادامه یک نقش تأییدشده و یک کانال تأیید انتخاب کنید."),
    "sr": ("Интерактивно подешавање", "КОНФИГУРАЦИЈА СЕРВЕРА", "Подесите поставке сервера помоћу компонената испод.", "Креиран канал за логове",
           "Подразумевани језик сервера (Опционо)", "Верификована улога (Обавезно)", "Потребна улога пре верификације (Опционо)", "Канал панела за верификацију (Обавезно)", "Префикс кода (Опционо)",
           "Није изабрано", "Нема (Опционо)",
           "Изаберите подразумевани језик сервера...", "Изаберите верификовану улогу...", "Изаберите потребну улогу за верификацију...", "Изаберите канал за верификацију...",
           "Очисти претходну улогу", "Постави прилагођени префикс", "Доврши подешавање",
           "Заврши", "Све обавезне поставке су конфигурисане! Кликните на '{button}' да завршите.", "Молимо изаберите верификовану улогу и канал за верификацију да наставите."),
    "hr": ("Interaktivno postavljanje", "KONFIGURACIJA POSLUŽITELJA", "Konfigurirajte postavke poslužitelja pomoću komponenti u nastavku.", "Stvoren kanal za zapis",
           "Zadani jezik poslužitelja (Izborno)", "Potvrđena uloga (Obavezno)", "Potrebna uloga prije potvrđivanja (Izborno)", "Kanal ploče za potvrđivanje (Obavezno)", "Prefiks koda (Izborno)",
           "Nije odabrano", "Ništa (Izborno)",
           "Odaberite zadani jezik poslužitelja...", "Odaberite potvrđenu ulogu...", "Odaberite potrebnu ulogu za potvrđivanje...", "Odaberite kanal za potvrđivanje...",
           "Ukloni prethodnu ulogu", "Postavi prilagođeni prefiks", "Dovrši postavljanje",
           "Završi", "Sve obavezne postavke su konfigurirane! Kliknite na '{button}' za dovršetak.", "Molimo odaberite potvrđenu ulogu i kanal za potvrđivanje za nastavak."),
    "bn": ("ইন্টারেক্টিভ সেটআপ", "সার্ভার কনফিগারেশন", "নিচের উপাদানগুলো ব্যবহার করে আপনার সার্ভার সেটিংস কনফিগার করুন।", "লগ চ্যানেল তৈরি করা হয়েছে",
           "ডিফল্ট সার্ভার ভাষা (ঐচ্ছিক)", "যাচাইকৃত ভূমিকা (প্রয়োজনীয়)", "প্রয়োজনীয় প্রাক-যাচাইকরণ ভূমিকা (ঐচ্ছিক)", "যাচাইকরণ প্যানেল চ্যানেল (প্রয়োজনীয়)", "কোড প্রিফিক্স (ঐচ্ছিক)",
           "নির্বাচিত হয়নি", "কোনোটিই নয় (ঐচ্ছিক)",
           "ডিফল্ট সার্ভার ভাষা চয়ন করুন...", "যাচাইকৃত ভূমিকা চয়ন করুন...", "যাচাই করার জন্য প্রয়োজনীয় ভূমিকা চয়ন করুন...", "যাচাইকরণ চ্যানেল চয়ন করুন...",
           "প্রাক-ভূমিকা সাফ করুন", "কাস্টম প্রিফিক্স সেট করুন", "সেটআপ সম্পূর্ণ করুন",
           "শেষ করুন", "সমস্ত প্রয়োজনীয় সেটিংস কনফিগার করা হয়েছে! চূড়ান্ত করতে '{button}' এ ক্লিক করুন।", "এগিয়ে যেতে দয়া করে একটি যাচাইকৃত ভূমিকা এবং যাচাইকরণ চ্যানেল নির্বাচন করুন।"),
    "bg": ("Интерактивна настройка", "КОНФИГУРАЦИЯ НА СЪРВЪРА", "Конфигурирайте настройките на сървъра си, като използвате компонентите по-долу.", "Създаден е канал за логове",
           "Сървър език по подразбиране (По избор)", "Потвърдена роля (Задължително)", "Необходима роля преди потвърждение (По избор)", "Канал за панела за потвърждение (Задължително)", "Префикс на код (По избор)",
           "Не е избрано", "Няма (По избор)",
           "Изберете език на сървъра по подразбиране...", "Изберете потвърдена роля...", "Изберете необходима роля за потвърждение...", "Изберете канал за потвърждение...",
           "Изчисти предварителната роля", "Задай персонализиран префикс", "Завърши настройката",
           "Завърши", "Всички задължителни настройки са конфигурирани! Кликнете върху „{button}“, за да завършите.", "Моля, изберете потвърдена роля и канал за потвърждение, за да продължите."),
    "ca": ("Configuració interactiva", "CONFIGURACIÓ DEL SERVIDOR", "Configura els paràmetres del teu servidor amb els components següents.", "Canal de registres creat",
           "Idioma predeterminat del servidor (Opcional)", "Rol verificat (Obligatori)", "Rol previ requerit per verificar (Opcional)", "Canal del panell de verificació (Obligatori)", "Prefix del codi (Opcional)",
           "No seleccionat", "Cap (Opcional)",
           "Tria l'idioma predeterminat del servidor...", "Tria el rol verificat...", "Tria el rol requerit per verificar...", "Tria el canal de verificació...",
           "Neteja el rol previ", "Estableix un prefix personalitzat", "Completa la configuració",
           "Finalitza", "Tots els paràmetres obligatoris estan configurats! Clica a «{button}» per finalitzar.", "Selecciona un rol verificat i un canal de verificació per continuar."),
}

def get_wizard_text(code) -> dict:
    row = _WIZARD.get(code or DEFAULT_LANGUAGE, _WIZARD[DEFAULT_LANGUAGE])
    text = dict(zip(_WIZARD_KEYS, row))
    text["footer_ready"] = text["footer_ready"].replace("{button}", text["btn_finish"])
    return text

_VRC_MODAL = {
    "en": ("VRChat Verification", "What is your VRChat user id?"),
    "de": ("VRChat-Verifizierung", "Wie lautet deine VRChat-Benutzer-ID?"),
    "es": ("Verificación de VRChat", "¿Cuál es tu ID de usuario de VRChat?"),
    "es-419": ("Verificación de VRChat", "¿Cuál es tu ID de usuario de VRChat?"),
    "it": ("Verifica VRChat", "Qual è il tuo ID utente VRChat?"),
    "hu": ("VRChat-hitelesítés", "Mi a VRChat felhasználói azonosítód?"),
    "nl": ("VRChat-verificatie", "Wat is je VRChat-gebruikers-ID?"),
    "pl": ("Weryfikacja VRChat", "Jakie jest twoje ID użytkownika VRChat?"),
    "pt-BR": ("Verificação do VRChat", "Qual é o seu ID de usuário do VRChat?"),
    "ro": ("Verificare VRChat", "Care este ID-ul tău de utilizator VRChat?"),
    "sv": ("VRChat-verifiering", "Vad är ditt VRChat-användar-ID?"),
    "vi": ("Xác minh VRChat", "ID người dùng VRChat của bạn là gì?"),
    "tr": ("VRChat Doğrulaması", "VRChat kullanıcı kimliğin nedir?"),
    "cs": ("Ověření VRChat", "Jaké je tvé uživatelské ID ve VRChatu?"),
    "ru": ("Верификация VRChat", "Какой у вас ID пользователя VRChat?"),
    "uk": ("Верифікація VRChat", "Який у вас ID користувача VRChat?"),
    "th": ("การยืนยัน VRChat", "User ID VRChat ของคุณคืออะไร"),
    "zh-CN": ("VRChat 验证", "你的 VRChat 用户 ID 是什么？"),
    "zh-TW": ("VRChat 驗證", "你的 VRChat 使用者 ID 是什麼？"),
    "ja": ("VRChat認証", "あなたのVRChatユーザーIDは何ですか？"),
    "ko": ("VRChat 인증", "VRChat 사용자 ID가 무엇인가요?"),
    "fr": ("Vérification VRChat", "Quel est votre ID d'utilisateur VRChat ?"),
    "ar": ("التحقق من VRChat", "ما هو معرف المستخدم (User ID) الخاص بك في VRChat؟"),
    "id": ("Verifikasi VRChat", "Apa ID pengguna VRChat Anda?"),
    "pt-PT": ("Verificação do VRChat", "Qual é o seu ID de utilizador do VRChat?"),
    "fil": ("Pag-verify sa VRChat", "Ano ang iyong VRChat user ID?"),
    "he": ("אימות VRChat", "מהו מזהה המשתמש (User ID) שלך ב-VRChat?"),
    "fi": ("VRChat-vahvistus", "Mikä on VRChat-käyttäjätunnuksesi (User ID)?"),
    "ms": ("Pengesahan VRChat", "Apakah ID pengguna VRChat anda?"),
    "sk": ("Overenie VRChat", "Aké je tvoje užívateľské ID vo VRChate?"),
    "hi": ("VRChat सत्यापन", "आपकी VRChat यूज़र ID क्या है?"),
    "el": ("Επαλήθευση VRChat", "Ποιο είναι το αναγνωριστικό χρήστη (User ID) στο VRChat;"),
    "da": ("VRChat-verifikation", "Hvad er dit VRChat-bruger-ID?"),
    "nb": ("VRChat-verifisering", "Hva er din VRChat-bruker-ID?"),
    "fa": ("تأیید VRChat", "شناسه کاربر (User ID) شما در VRChat چیست؟"),
    "sr": ("Верификација за VRChat", "Који је ваш VRChat кориснички ID?"),
    "hr": ("VRChat potvrđivanje", "Koji je vaš VRChat korisnički ID?"),
    "bn": ("VRChat যাচাইকরণ", "আপনার VRChat ব্যবহারকারী আইডি (User ID) কী?"),
    "bg": ("Потвърждение за VRChat", "Какъв е вашият потребителски ID във VRChat?"),
    "ca": ("Verificació de VRChat", "Quin és el teu ID d'usuari de VRChat?"),
}

def get_vrc_modal_text(code) -> tuple[str, str]:
    return _VRC_MODAL.get(code or DEFAULT_LANGUAGE, _VRC_MODAL[DEFAULT_LANGUAGE])

SUPPORT = "[Noodle's Nexus](https://discord.gg/PeXzxBeUcB)"

_NOTICE_TITLES = {
    "en": ("Error", "Success", "Warning"),
    "de": ("Fehler", "Erfolg", "Warnung"),
    "es": ("Error", "Éxito", "Advertencia"),
    "es-419": ("Error", "Éxito", "Advertencia"),
    "it": ("Errore", "Successo", "Avviso"),
    "hu": ("Hiba", "Siker", "Figyelmeztetés"),
    "nl": ("Fout", "Gelukt", "Waarschuwing"),
    "pl": ("Błąd", "Sukces", "Ostrzeżenie"),
    "pt-BR": ("Erro", "Sucesso", "Aviso"),
    "ro": ("Eroare", "Succes", "Avertisment"),
    "sv": ("Fel", "Lyckades", "Varning"),
    "vi": ("Lỗi", "Thành công", "Cảnh báo"),
    "tr": ("Hata", "Başarılı", "Uyarı"),
    "cs": ("Chyba", "Úspěch", "Upozornění"),
    "ru": ("Ошибка", "Успешно", "Предупреждение"),
    "uk": ("Помилка", "Успішно", "Попередження"),
    "th": ("ข้อผิดพลาด", "สำเร็จ", "คำเตือน"),
    "zh-CN": ("错误", "成功", "警告"),
    "zh-TW": ("錯誤", "成功", "警告"),
    "ja": ("エラー", "成功", "警告"),
    "ko": ("오류", "성공", "경고"),
    "fr": ("Erreur", "Succès", "Avertissement"),
    "ar": ("خطأ", "نجاح", "تحذير"),
    "id": ("Galat", "Berhasil", "Peringatan"),
    "pt-PT": ("Erro", "Sucesso", "Aviso"),
    "fil": ("Mali", "Tagumpay", "Babala"),
    "he": ("שגיאה", "הצלחה", "אזהרה"),
    "fi": ("Virhe", "Onnistui", "Varoitus"),
    "ms": ("Ralat", "Berjaya", "Amaran"),
    "sk": ("Chyba", "Úspech", "Upozornenie"),
    "hi": ("त्रुटि", "सफलता", "चेतावनी"),
    "el": ("Σφάλμα", "Επιτυχία", "Προειδοποίηση"),
    "da": ("Fejl", "Succes", "Advarsel"),
    "nb": ("Feil", "Vellykket", "Advarsel"),
    "fa": ("خطا", "موفقیت", "هشدار"),
    "sr": ("Грешка", "Успешно", "Упозорење"),
    "hr": ("Greška", "Uspješno", "Upozorenje"),
    "bn": ("ত্রুটি", "সফল", "সতর্কতা"),
    "bg": ("Грешка", "Успех", "Предупреждение"),
    "ca": ("Error", "Èxit", "Avís"),
}

def get_notice_titles(code) -> dict:
    error, success, warning = _NOTICE_TITLES.get(code or DEFAULT_LANGUAGE, _NOTICE_TITLES[DEFAULT_LANGUAGE])
    return {"error": error, "success": success, "warning": warning}

_MESSAGES = {
    "en": {
        "banned_discord": "❌ Your Discord account was banned by the administration team for O-SAVS.\nIf you believe this ban was issued in error you may appeal by joining the {support} support server.",
        "banned_vrchat": "❌ Your VRChat account was banned by the administration team for O-SAVS.\nIf you believe this ban was issued in error you may appeal by joining the {support} support server.",
        "linked_discord": "❌ Your Discord account is already linked to VRChat ID (`{vrc_id}`).\nIf you need to unlink this account, you may join the {support} support server.",
        "linked_vrchat": "❌ The VRChat account (`{vrc_id}`) is already linked to another Discord user.",
        "fetch_failed": "❌ Failed to fetch VRChat profile data. Please verify your User ID or try again later.",
        "code_missing": "❌ Verification code was **not found** in your VRChat bio. Make sure you entered it correctly.",
        "not_age_verified": "❌ Your VRChat account is **not age verified**. Official VRChat 18+ verification is required.",
        "verified": "✅ **Verification complete!**\nYou have been age verified in **{guild}** and synced across all eligible O-SAVS servers.\nYou may now remove the verification code from your VRChat profile.",
        "linked": "✅ **Account Linked!**\nYour VRChat age verification has been recorded globally. If you did not receive the role in **{guild}**, ensure you meet any required role prerequisites.",
        "required_role": "❌ You must have the {role} role before you can age verify in this server.",
        "maintenance": "⚠️ **Under Maintenance**\nO-SAVS is currently undergoing maintenance, so age verification is temporarily unavailable.\nPlease try again later. Updates are posted in the {support} support server.",
        "data_delete_prompt": "⚠️ **Delete Your Data?**\nThis will permanently delete your O-SAVS verification record and remove your verified role from **every server we share**. You will lose access to age-gated channels in those servers until you verify again.\n\nThis can't be undone, but you can verify again at any time.",
        "data_delete_servers": "**Servers you'll be unverified in ({count}):**",
        "data_delete_more": "+{count} more",
        "data_delete_ban_note": "Records of global bans are kept to enforce them and aren't affected by this command. See the Privacy Policy.",
        "data_delete_confirm_button": "Delete my data",
        "data_delete_cancel_button": "Cancel",
        "data_delete_none": "ℹ️ **Nothing to Delete**\nO-SAVS has no verification record for your account.",
        "data_delete_none_banned": "ℹ️ **Nothing to Delete**\nO-SAVS has no verification record for your account. Records of global bans are kept to enforce them and can't be deleted with this command. See the Privacy Policy.",
        "data_delete_pending": "⚠️ **Already Waiting**\nYou already have a deletion confirmation open. Use its buttons, or wait for it to expire.",
        "data_delete_cancelled": "✅ **Cancelled**\nNothing was deleted.",
        "data_delete_expired": "⚠️ **Confirmation Expired**\nNothing was deleted. Run the command again if you still want to delete your data.",
        "data_delete_working": "⏳ **Deleting Your Data...**\nThis can take a little while if you share many servers with me.",
        "data_delete_done": "✅ **Data Deleted**\nYour O-SAVS verification record has been deleted, and your verified role was removed in **{removed}** server(s).\nYou can verify again at any time with the Age Verify button.",
        "data_delete_done_partial": "⚠️ **Data Deleted, Some Roles Remain**\nYour O-SAVS verification record has been deleted, and your verified role was removed in **{removed}** server(s). I couldn't remove it in: {servers}\nAsk that server's staff to remove it. You can verify again at any time with the Age Verify button.",
        "data_delete_failed": "❌ **Something Went Wrong**\nYour data could not be deleted, and nothing was changed. Please try again, or contact us in the {support} support server.",
        "invalid_title": "Invalid Input!",
        "invalid_body": "Could not detect a valid VRChat User ID.\nPlease paste your **profile link** (e.g. `https://vrchat.com/home/user/usr_...`) or raw **User ID** (`usr_...`).\nIf you believe this is an error you may get assistance in the {support} support server.\n\nYou entered: `{input}`",
    },
    "de": {
        "banned_discord": "❌ Dein Discord-Konto wurde vom Administrationsteam von O-SAVS gesperrt.\nWenn du glaubst, dass die Sperre zu Unrecht erfolgt ist, kannst du Einspruch einlegen, indem du dem Support-Server {support} beitrittst.",
        "banned_vrchat": "❌ Dein VRChat-Konto wurde vom Administrationsteam von O-SAVS gesperrt.\nWenn du glaubst, dass die Sperre zu Unrecht erfolgt ist, kannst du Einspruch einlegen, indem du dem Support-Server {support} beitrittst.",
        "linked_discord": "❌ Dein Discord-Konto ist bereits mit der VRChat-ID (`{vrc_id}`) verknüpft.\nWenn du die Verknüpfung aufheben möchtest, tritt dem Support-Server {support} bei.",
        "linked_vrchat": "❌ Das VRChat-Konto (`{vrc_id}`) ist bereits mit einem anderen Discord-Nutzer verknüpft.",
        "fetch_failed": "❌ Die VRChat-Profildaten konnten nicht abgerufen werden. Bitte überprüfe deine Nutzer-ID oder versuche es später erneut.",
        "code_missing": "❌ Der Verifizierungscode wurde in deiner VRChat-Bio **nicht gefunden**. Stelle sicher, dass du ihn korrekt eingegeben hast.",
        "not_age_verified": "❌ Dein VRChat-Konto ist **nicht altersverifiziert**. Die offizielle VRChat-18+-Verifizierung ist erforderlich.",
        "verified": "✅ **Verifizierung abgeschlossen!**\nDein Alter wurde auf **{guild}** verifiziert und mit allen berechtigten O-SAVS-Servern synchronisiert.\nDu kannst den Verifizierungscode jetzt aus deinem VRChat-Profil entfernen.",
        "linked": "✅ **Konto verknüpft!**\nDeine VRChat-Altersverifizierung wurde global gespeichert. Falls du auf **{guild}** keine Rolle erhalten hast, prüfe, ob du alle erforderlichen Rollenvoraussetzungen erfüllst.",
        "required_role": "❌ Du benötigst die Rolle {role}, bevor du dein Alter auf diesem Server verifizieren kannst.",
        "maintenance": "⚠️ **Wartungsarbeiten**\nO-SAVS wird derzeit gewartet, daher ist die Altersverifizierung vorübergehend nicht verfügbar.\nBitte versuche es später erneut. Updates findest du auf dem Support-Server {support}.",
        "data_delete_prompt": "⚠️ **Deine Daten löschen?**\nDadurch werden dein O-SAVS-Verifizierungsdatensatz permanent gelöscht und deine verifizierte Rolle von **jedem gemeinsamen Server** entfernt. Du verlierst den Zugriff auf altersbeschränkte Kanäle in diesen Servern, bis du dich erneut verifizierst.\n\nDies kann nicht rückgängig gemacht werden, aber du kannst dich jederzeit wieder verifizieren.",
        "data_delete_servers": "**Server, auf denen deine Verifizierung aufgehoben wird ({count}):**",
        "data_delete_more": "+{count} weitere",
        "data_delete_ban_note": "Datensätze globaler Banns werden zur Durchsetzung aufbewahrt und sind von diesem Befehl nicht betroffen. Siehe die Datenschutzrichtlinie.",
        "data_delete_confirm_button": "Meine Daten löschen",
        "data_delete_cancel_button": "Abbrechen",
        "data_delete_none": "ℹ️ **Nichts zu löschen**\nO-SAVS hat keinen Verifizierungsdatensatz für dein Konto.",
        "data_delete_none_banned": "ℹ️ **Nichts zu löschen**\nO-SAVS hat keinen Verifizierungsdatensatz für dein Konto. Datensätze globaler Banns werden zur Durchsetzung aufbewahrt und können nicht mit diesem Befehl gelöscht werden. Siehe die Datenschutzrichtlinie.",
        "data_delete_pending": "⚠️ **Bereits ausstehend**\nDu hast bereits eine offene Löschbestätigung. Verwende deren Buttons oder warte, bis sie abläuft.",
        "data_delete_cancelled": "✅ **Abgebrochen**\nEs wurde nichts gelöscht.",
        "data_delete_expired": "⚠️ **Bestätigung abgelaufen**\nEs wurde nichts gelöscht. Führe den Befehl erneut aus, wenn du deine Daten immer noch löschen möchtest.",
        "data_delete_working": "⏳ **Deine Daten werden gelöscht...**\nDies kann einen Moment dauern, wenn du viele Server mit mir teilst.",
        "data_delete_done": "✅ **Daten gelöscht**\nDein O-SAVS-Verifizierungsdatensatz wurde gelöscht und deine verifizierte Rolle wurde in **{removed}** Server(n) entfernt.\nDu kannst dich jederzeit wieder über den Button „Alter verifizieren“ verifizieren.",
        "data_delete_done_partial": "⚠️ **Daten gelöscht, einige Rollen verbleiben**\nDein O-SAVS-Verifizierungsdatensatz wurde gelöscht und deine verifizierte Rolle wurde in **{removed}** Server(n) entfernt. Ich konnte sie hier nicht entfernen: {servers}\nBitte das Team dieses Servers, sie zu entfernen. Du kannst dich jederzeit wieder über den Button „Alter verifizieren“ verifizieren.",
        "data_delete_failed": "❌ **Etwas ist schiefgelaufen**\nDeine Daten konnten nicht gelöscht werden und es wurde nichts geändert. Bitte versuche es erneut oder kontaktiere uns im Support-Server {support}.",
        "invalid_title": "Ungültige Eingabe!",
        "invalid_body": "Es konnte keine gültige VRChat-Nutzer-ID erkannt werden.\nBitte füge deinen **Profil-Link** (z. B. `https://vrchat.com/home/user/usr_...`) oder die reine **Nutzer-ID** (`usr_...`) ein.\nWenn du glaubst, dass es sich um einen Fehler handelt, erhältst du Hilfe auf dem Support-Server {support}.\n\nDeine Eingabe: `{input}`",
    },
    "es": {
        "banned_discord": "❌ Tu cuenta de Discord fue bloqueada por el equipo de administración de O-SAVS.\nSi crees que este bloqueo se aplicó por error, puedes apelar uniéndote al servidor de soporte {support}.",
        "banned_vrchat": "❌ Tu cuenta de VRChat fue bloqueada por el equipo de administración de O-SAVS.\nSi crees que este bloqueo se aplicó por error, puedes apelar uniéndote al servidor de soporte {support}.",
        "linked_discord": "❌ Tu cuenta de Discord ya está vinculada al ID de VRChat (`{vrc_id}`).\nSi necesitas desvincular esta cuenta, puedes unirte al servidor de soporte {support}.",
        "linked_vrchat": "❌ La cuenta de VRChat (`{vrc_id}`) ya está vinculada a otro usuario de Discord.",
        "fetch_failed": "❌ No se pudieron obtener los datos del perfil de VRChat. Comprueba tu ID de usuario o inténtalo de nuevo más tarde.",
        "code_missing": "❌ El código de verificación **no se encontró** en tu biografía de VRChat. Asegúrate de haberlo escrito correctamente.",
        "not_age_verified": "❌ Tu cuenta de VRChat **no tiene la edad verificada**. Se requiere la verificación oficial de VRChat 18+.",
        "verified": "✅ **¡Verificación completada!**\nTu edad ha sido verificada en **{guild}** y sincronizada con todos los servidores de O-SAVS elegibles.\nYa puedes quitar el código de verificación de tu perfil de VRChat.",
        "linked": "✅ **¡Cuenta vinculada!**\nTu verificación de edad de VRChat se ha registrado de forma global. Si no recibiste el rol en **{guild}**, asegúrate de cumplir los requisitos de rol necesarios.",
        "required_role": "❌ Debes tener el rol {role} antes de poder verificar tu edad en este servidor.",
        "maintenance": "⚠️ **En mantenimiento**\nO-SAVS está en mantenimiento, por lo que la verificación de edad no está disponible temporalmente.\nInténtalo de nuevo más tarde. Las novedades se publican en el servidor de soporte {support}.",
        "data_delete_prompt": "⚠️ **¿Eliminar tus datos?**\nEsto eliminará permanentemente tu registro de verificación de O-SAVS y quitará tu rol de verificado de **todos los servidores que compartimos**. Perderás el acceso a los canales con restricción de edad en esos servidores hasta que te verifiques de nuevo.\n\nEsto no se puede deshacer, pero puedes volver a verificarte en cualquier momento.",
        "data_delete_servers": "**Servidores en los que se te quitará la verificación ({count}):**",
        "data_delete_more": "+{count} más",
        "data_delete_ban_note": "Los registros de suspensiones globales se conservan para hacerlas cumplir y no se ven afectados por este comando. Consulta la Política de Privacidad.",
        "data_delete_confirm_button": "Eliminar mis datos",
        "data_delete_cancel_button": "Cancelar",
        "data_delete_none": "ℹ️ **Nada que eliminar**\nO-SAVS no tiene ningún registro de verificación para tu cuenta.",
        "data_delete_none_banned": "ℹ️ **Nada que eliminar**\nO-SAVS no tiene ningún registro de verificación para tu cuenta. Los registros de suspensiones globales se conservan para hacerlas cumplir y no se pueden eliminar con este comando. Consulta la Política de Privacidad.",
        "data_delete_pending": "⚠️ **Ya hay una solicitud pendiente**\nYa tienes abierta una confirmación de eliminación. Usa sus botones o espera a que expire.",
        "data_delete_cancelled": "✅ **Cancelado**\nNo se ha eliminado nada.",
        "data_delete_expired": "⚠️ **Confirmación caducada**\nNo se ha eliminado nada. Ejecuta el comando de nuevo si todavía quieres eliminar tus datos.",
        "data_delete_working": "⏳ **Eliminando tus datos...**\nEsto puede tardar un poco si compartes muchos servidores conmigo.",
        "data_delete_done": "✅ **Datos eliminados**\nTu registro de verificación de O-SAVS ha sido eliminado y tu rol de verificado fue removido en **{removed}** servidor(es).\nPuedes volver a verificarte en cualquier momento con el botón Verificar edad.",
        "data_delete_done_partial": "⚠️ **Datos eliminados, algunos roles permanecen**\nTu registro de verificación de O-SAVS ha sido eliminado y tu rol de verificado fue removido en **{removed}** servidor(es). No pude removerlo en: {servers}\nPide al personal de ese servidor que lo haga. Puedes volver a verificarte en cualquier momento con el botón Verificar edad.",
        "data_delete_failed": "❌ **Algo ha salido mal**\nTus datos no se pudieron eliminar y no se cambió nada. Por favor, inténtalo de nuevo o contáctanos en el servidor de soporte {support}.",
        "invalid_title": "¡Entrada no válida!",
        "invalid_body": "No se pudo detectar un ID de usuario de VRChat válido.\nPega el **enlace de tu perfil** (p. ej., `https://vrchat.com/home/user/usr_...`) o el **ID de usuario** (`usr_...`).\nSi crees que se trata de un error, puedes obtener ayuda en el servidor de soporte {support}.\n\nHas introducido: `{input}`",
    },
    "es-419": {
        "banned_discord": "❌ Tu cuenta de Discord fue baneada por el equipo de administración de O-SAVS.\nSi crees que este baneo se aplicó por error, puedes apelar uniéndote al servidor de soporte {support}.",
        "banned_vrchat": "❌ Tu cuenta de VRChat fue baneada por el equipo de administración de O-SAVS.\nSi crees que este baneo se aplicó por error, puedes apelar uniéndote al servidor de soporte {support}.",
        "linked_discord": "❌ Tu cuenta de Discord ya está vinculada al ID de VRChat (`{vrc_id}`).\nSi necesitas desvincular esta cuenta, puedes unirte al servidor de soporte {support}.",
        "linked_vrchat": "❌ La cuenta de VRChat (`{vrc_id}`) ya está vinculada a otro usuario de Discord.",
        "fetch_failed": "❌ No se pudieron obtener los datos del perfil de VRChat. Verifica tu ID de usuario o inténtalo de nuevo más tarde.",
        "code_missing": "❌ El código de verificación **no se encontró** en tu biografía de VRChat. Asegúrate de haberlo ingresado correctamente.",
        "not_age_verified": "❌ Tu cuenta de VRChat **no cuenta con verificación de edad**. Se requiere la verificación oficial de VRChat 18+.",
        "verified": "✅ **¡Verificación completada!**\nTu edad fue verificada en **{guild}** y sincronizada con todos los servidores de O-SAVS elegibles.\nYa puedes quitar el código de verificación de tu perfil de VRChat.",
        "linked": "✅ **¡Cuenta vinculada!**\nTu verificación de edad de VRChat quedó registrada de forma global. Si no recibiste el rol en **{guild}**, asegúrate de cumplir con los requisitos de rol necesarios.",
        "required_role": "❌ Debes tener el rol {role} antes de poder verificar tu edad en este servidor.",
        "maintenance": "⚠️ **En mantenimiento**\nO-SAVS está en mantenimiento, por lo que la verificación de edad no está disponible por el momento.\nInténtalo de nuevo más tarde. Las novedades se publican en el servidor de soporte {support}.",
        "data_delete_prompt": "⚠️ **¿Eliminar tus datos?**\nEsto eliminará permanentemente tu registro de verificación de O-SAVS y quitará tu rol de verificado de **todos los servidores que compartimos**. Perderás el acceso a los canales con restricción de edad en esos servidores hasta que te verifiques de nuevo.\n\nEsto no se puede deshacer, pero puedes volver a verificarte en cualquier momento.",
        "data_delete_servers": "**Servidores en los que se te quitará la verificación ({count}):**",
        "data_delete_more": "+{count} más",
        "data_delete_ban_note": "Los registros de suspensiones globales se conservan para hacerlas cumplir y no se ven afectados por este comando. Consulta la Política de Privacidad.",
        "data_delete_confirm_button": "Eliminar mis datos",
        "data_delete_cancel_button": "Cancelar",
        "data_delete_none": "ℹ️ **No hay nada que eliminar**\nO-SAVS no tiene ningún registro de verificación para tu cuenta.",
        "data_delete_none_banned": "ℹ️ **No hay nada que eliminar**\nO-SAVS no tiene ningún registro de verificación para tu cuenta. Los registros de suspensiones globales se conservan para hacerlas cumplir y no se pueden eliminar con este comando. Consulta la Política de Privacidad.",
        "data_delete_pending": "⚠️ **Ya hay una confirmación en espera**\nYa tienes abierta una confirmación de eliminación. Usa sus botones o espera a que expire.",
        "data_delete_cancelled": "✅ **Cancelado**\nNo se eliminó nada.",
        "data_delete_expired": "⚠️ **La confirmación ha expirado**\nNo se eliminó nada. Vuelve a ejecutar el comando si aún deseas eliminar tus datos.",
        "data_delete_working": "⏳ **Eliminando tus datos...**\nEsto puede tomar un momento si compartes muchos servidores conmigo.",
        "data_delete_done": "✅ **Datos eliminados**\nTu registro de verificación de O-SAVS ha sido eliminado y tu rol de verificado fue removido en **{removed}** servidor(es).\nPuedes volver a verificarte en cualquier momento con el botón de Verificar edad.",
        "data_delete_done_partial": "⚠️ **Datos eliminados, algunos roles permanecen**\nTu registro de verificación de O-SAVS ha sido eliminado y tu rol de verificado fue removido en **{removed}** servidor(es). No pude removerlo en: {servers}\nPide al personal de ese servidor que lo elimine. Puedes volver a verificarte en cualquier momento con el botón de Verificar edad.",
        "data_delete_failed": "❌ **Algo salió mal**\nTus datos no se pudieron eliminar y no se cambió nada. Inténtalo de nuevo o contáctanos en el servidor de soporte {support}.",
        "invalid_title": "¡Entrada no válida!",
        "invalid_body": "No se pudo detectar un ID de usuario de VRChat válido.\nPega el **enlace de tu perfil** (p. ej., `https://vrchat.com/home/user/usr_...`) o el **ID de usuario** (`usr_...`).\nSi crees que es un error, puedes recibir ayuda en el servidor de soporte {support}.\n\nIngresaste: `{input}`",
    },
    "it": {
        "banned_discord": "❌ Il tuo account Discord è stato bannato dal team di amministrazione di O-SAVS.\nSe ritieni che il ban sia stato emesso per errore, puoi presentare ricorso unendoti al server di supporto {support}.",
        "banned_vrchat": "❌ Il tuo account VRChat è stato bannato dal team di amministrazione di O-SAVS.\nSe ritieni che il ban sia stato emesso per errore, puoi presentare ricorso unendoti al server di supporto {support}.",
        "linked_discord": "❌ Il tuo account Discord è già collegato all'ID VRChat (`{vrc_id}`).\nSe devi scollegare questo account, puoi unirti al server di supporto {support}.",
        "linked_vrchat": "❌ L'account VRChat (`{vrc_id}`) è già collegato a un altro utente Discord.",
        "fetch_failed": "❌ Impossibile recuperare i dati del profilo VRChat. Controlla il tuo ID utente o riprova più tardi.",
        "code_missing": "❌ Il codice di verifica **non è stato trovato** nella tua bio di VRChat. Assicurati di averlo inserito correttamente.",
        "not_age_verified": "❌ Il tuo account VRChat **non è verificato per età**. È richiesta la verifica ufficiale VRChat 18+.",
        "verified": "✅ **Verifica completata!**\nLa tua età è stata verificata in **{guild}** e sincronizzata su tutti i server O-SAVS idonei.\nOra puoi rimuovere il codice di verifica dal tuo profilo VRChat.",
        "linked": "✅ **Account collegato!**\nLa tua verifica dell'età di VRChat è stata registrata a livello globale. Se non hai ricevuto il ruolo in **{guild}**, assicurati di soddisfare i requisiti di ruolo richiesti.",
        "required_role": "❌ Devi avere il ruolo {role} prima di poter verificare la tua età in questo server.",
        "maintenance": "⚠️ **In manutenzione**\nO-SAVS è attualmente in manutenzione, quindi la verifica dell'età è temporaneamente non disponibile.\nRiprova più tardi. Gli aggiornamenti vengono pubblicati nel server di supporto {support}.",
        "data_delete_prompt": "⚠️ **Eliminare i tuoi dati?**\nQuesto eliminerà permanentemente il tuo record di verifica O-SAVS e rimuoverà il tuo ruolo verificato da **ogni server che condividiamo**. Perderai l'accesso ai canali protetti da età in quei server finché non ti verificherai di nuovo.\n\nQuesta azione non può essere annullata, ma puoi verificarti nuovamente in qualsiasi momento.",
        "data_delete_servers": "**Server in cui la verifica verrà rimossa ({count}):**",
        "data_delete_more": "+altri {count}",
        "data_delete_ban_note": "I registri dei ban globali vengono conservati per farli rispettare e non sono interessati da questo comando. Vedi l'Informativa sulla privacy.",
        "data_delete_confirm_button": "Elimina i miei dati",
        "data_delete_cancel_button": "Annulla",
        "data_delete_none": "ℹ️ **Nessun dato da eliminare**\nO-SAVS non ha alcun record di verifica per il tuo account.",
        "data_delete_none_banned": "ℹ️ **Nessun dato da eliminare**\nO-SAVS non ha alcun record di verifica per il tuo account. I registri dei ban globali vengono conservati per farli rispettare e non possono essere eliminati con questo comando. Vedi l'Informativa sulla privacy.",
        "data_delete_pending": "⚠️ **Conferma già in corso**\nHai già una conferma di eliminazione aperta. Usa i suoi pulsanti o attendi che scada.",
        "data_delete_cancelled": "✅ **Annullato**\nNon è stato eliminato nulla.",
        "data_delete_expired": "⚠️ **Conferma scaduta**\nNon è stato eliminato nulla. Esegui nuovamente il comando se desideri ancora eliminare i tuoi dati.",
        "data_delete_working": "⏳ **Eliminazione dei dati in corso...**\nPotrebbe volerci un po' se condividi molti server con me.",
        "data_delete_done": "✅ **Dati eliminati**\nIl tuo record di verifica O-SAVS è stato eliminato e il tuo ruolo verificato è stato rimosso in **{removed}** server.\nPuoi verificarti di nuovo in qualsiasi momento con il pulsante Verifica età.",
        "data_delete_done_partial": "⚠️ **Dati eliminati, alcuni ruoli rimangono**\nIl tuo record di verifica O-SAVS è stato eliminato e il tuo ruolo verificato è stato rimosso in **{removed}** server. Non sono riuscito a rimuoverlo in: {servers}\nChiedi allo staff di quel server di rimuoverlo. Puoi verificarti di nuovo in qualsiasi momento con il pulsante Verifica età.",
        "data_delete_failed": "❌ **Qualcosa è andato storto**\nI tuoi dati non hanno potuto essere eliminati e nulla è stato modificato. Riprova o contattaci nel server di supporto {support}.",
        "invalid_title": "Input non valido!",
        "invalid_body": "Impossibile rilevare un ID utente VRChat valido.\nIncolla il **link del tuo profilo** (es. `https://vrchat.com/home/user/usr_...`) oppure l'**ID utente** (`usr_...`).\nSe ritieni che sia un errore, puoi ricevere assistenza nel server di supporto {support}.\n\nHai inserito: `{input}`",
    },
    "hu": {
        "banned_discord": "❌ A Discord-fiókodat az O-SAVS adminisztrátori csapata kitiltotta.\nHa úgy gondolod, hogy a kitiltás tévedésből történt, fellebbezhetsz, ha csatlakozol a(z) {support} támogatói szerverhez.",
        "banned_vrchat": "❌ A VRChat-fiókodat az O-SAVS adminisztrátori csapata kitiltotta.\nHa úgy gondolod, hogy a kitiltás tévedésből történt, fellebbezhetsz, ha csatlakozol a(z) {support} támogatói szerverhez.",
        "linked_discord": "❌ A Discord-fiókod már össze van kapcsolva a(z) `{vrc_id}` VRChat-azonosítóval.\nHa le kell választanod a fiókot, csatlakozz a(z) {support} támogatói szerverhez.",
        "linked_vrchat": "❌ A(z) `{vrc_id}` VRChat-fiók már egy másik Discord-felhasználóhoz van kapcsolva.",
        "fetch_failed": "❌ Nem sikerült lekérni a VRChat-profil adatait. Ellenőrizd a felhasználói azonosítót, vagy próbáld újra később.",
        "code_missing": "❌ Az igazolókód **nem található** a VRChat-bioban. Ellenőrizd, hogy helyesen írtad-e be.",
        "not_age_verified": "❌ A VRChat-fiókod **nem életkor-ellenőrzött**. A hivatalos VRChat 18+ ellenőrzés szükséges.",
        "verified": "✅ **Hitelesítés befejezve!**\nA korod igazolva lett a(z) **{guild}** szerveren, és szinkronizálva lett az összes jogosult O-SAVS-szerverrel.\nMost már eltávolíthatod az igazolókódot a VRChat-profilodból.",
        "linked": "✅ **Fiók összekapcsolva!**\nA VRChat-életkorigazolásod globálisan rögzítésre került. Ha nem kaptad meg a rangot a(z) **{guild}** szerveren, ellenőrizd, hogy teljesíted-e az előírt rangfeltételeket.",
        "required_role": "❌ Szükséged van a(z) {role} rangra, mielőtt igazolhatnád a korodat ezen a szerveren.",
        "maintenance": "⚠️ **Karbantartás alatt**\nAz O-SAVS jelenleg karbantartás alatt áll, ezért a korellenőrzés átmenetileg nem érhető el.\nPróbáld újra később. A frissítéseket a(z) {support} támogatói szerveren tesszük közzé.",
        "data_delete_prompt": "⚠️ **Törlod az adataidat?**\nEz véglegesen törli az O-SAVS hitelesítési rekordodat, és eltávolítja a hitelesített szerepkörödet **minden közös szerverünkről**. Elveszíted a hozzáférést a korhatáros csatornákhoz ezeken a szervereken, amíg újra nem hitelesíted magad.\n\nEzt nem lehet visszavonni, de bármikor újra hitelesítheted magad.",
        "data_delete_servers": "**Szerverek, amelyekről le leszsz hitelesítve ({count}):**",
        "data_delete_more": "+{count} további",
        "data_delete_ban_note": "A globális kitiltások adatait a betartatásuk érdekében megőrizzük, és ez a parancs nem érinti őket. Lásd az Adatvédelmi Irányelveket.",
        "data_delete_confirm_button": "Adataim törlése",
        "data_delete_cancel_button": "Mégse",
        "data_delete_none": "ℹ️ **Nincs mit törölni**\nAz O-SAVS-nek nincs hitelesítési rekordja a fiókodhoz.",
        "data_delete_none_banned": "ℹ️ **Nincs mit törölni**\nAz O-SAVS-nek nincs hitelesítési rekordja a fiókodhoz. A globális kitiltások adatait a betartatásuk érdekében megőrizzük, és ezt a parancsot nem lehet törölni velük. Lásd az Adatvédelmi Irányelveket.",
        "data_delete_pending": "⚠️ **Már folyamatban van egy kérelem**\nMár van egy nyitott törlési megerősítésed. Használd a gombjait, vagy várd meg, amíg lejár.",
        "data_delete_cancelled": "✅ **Megszakítva**\nSemmi sem lett törölve.",
        "data_delete_expired": "⚠️ **A megerősítés lejárt**\nSemmi sem lett törölve. Futtasd újra a parancsot, ha még mindig törölni szeretnéd az adataidat.",
        "data_delete_working": "⏳ **Adatok törlése folyamatban...**\nEz eltarthat egy ideig, ha sok szervert osztasz meg velem.",
        "data_delete_done": "✅ **Adatok törölve**\nAz O-SAVS hitelesítési rekordod törölve lett, és a hitelesített szerepköröd eltávolításra került **{removed}** szerveren.\nBármikor újra hitelesítheted magad a Korellenőrzés gombbal.",
        "data_delete_done_partial": "⚠️ **Adatok törölve, néhány szerepkör megmaradt**\nAz O-SAVS hitelesítési rekordod törölve lett, és a hitelesített szerepköröd eltávolításra került **{removed}** szerveren. Itt nem tudtam eltávolítani: {servers}\nKérd meg az adott szerver személyzetét az eltávolításra. Bármikor újra hitelesítheted magad a Korellenőrzés gombbal.",
        "data_delete_failed": "❌ **Valami hiba történt**\nAz adataidat nem sikerült törölni, és semmi sem változott. Kérjük, próbáld újra, vagy lépj kapcsolatba velünk a(z) {support} támogatói szerveren.",
        "invalid_title": "Érvénytelen bevitel!",
        "invalid_body": "Nem található érvényes VRChat-felhasználóazonosító.\nIlleszd be a **profilod hivatkozását** (pl. `https://vrchat.com/home/user/usr_...`) vagy a nyers **felhasználóazonosítót** (`usr_...`).\nHa úgy gondolod, hogy ez hiba, segítséget kaphatsz a(z) {support} támogatói szerveren.\n\nA megadott érték: `{input}`",
    },
    "nl": {
        "banned_discord": "❌ Je Discord-account is door het beheerteam van O-SAVS verbannen.\nAls je denkt dat deze ban ten onrechte is opgelegd, kun je bezwaar maken door lid te worden van de supportserver {support}.",
        "banned_vrchat": "❌ Je VRChat-account is door het beheerteam van O-SAVS verbannen.\nAls je denkt dat deze ban ten onrechte is opgelegd, kun je bezwaar maken door lid te worden van de supportserver {support}.",
        "linked_discord": "❌ Je Discord-account is al gekoppeld aan VRChat-ID (`{vrc_id}`).\nAls je deze koppeling ongedaan wilt maken, kun je lid worden van de supportserver {support}.",
        "linked_vrchat": "❌ Het VRChat-account (`{vrc_id}`) is al gekoppeld aan een andere Discord-gebruiker.",
        "fetch_failed": "❌ Het ophalen van de VRChat-profielgegevens is mislukt. Controleer je gebruikers-ID of probeer het later opnieuw.",
        "code_missing": "❌ De verificatiecode is **niet gevonden** in je VRChat-bio. Controleer of je hem correct hebt ingevoerd.",
        "not_age_verified": "❌ Je VRChat-account is **niet leeftijdsgeverifieerd**. Officiële VRChat 18+-verificatie is vereist.",
        "verified": "✅ **Verificatie voltooid!**\nJe leeftijd is geverifieerd op **{guild}** en gesynchroniseerd met alle in aanmerking komende O-SAVS-servers.\nJe kunt de verificatiecode nu uit je VRChat-profiel verwijderen.",
        "linked": "✅ **Account gekoppeld!**\nJe VRChat-leeftijdsverificatie is wereldwijd vastgelegd. Als je de rol op **{guild}** niet hebt ontvangen, controleer dan of je aan de vereiste rolvoorwaarden voldoet.",
        "required_role": "❌ Je moet de rol {role} hebben voordat je je leeftijd op deze server kunt verifiëren.",
        "maintenance": "⚠️ **Onderhoud**\nO-SAVS wordt momenteel onderhouden, daarom is leeftijdsverificatie tijdelijk niet beschikbaar.\nProbeer het later opnieuw. Updates worden geplaatst op de supportserver {support}.",
        "data_delete_prompt": "⚠️ **Je gegevens verwijderen?**\nHiermee wordt je O-SAVS-verificatiedossier permanent verwijderd en je geverifieerde rol verwijderd van **elke server die we delen**. Je verliest de toegang tot kanalen met leeftijdsbeperking op die server(s) totdat je je opnieuw verifieert.\n\nDit kan niet ongedaan worden gemaakt, maar je kunt je op elk moment opnieuw verifiëren.",
        "data_delete_servers": "**Servers waarin je niet meer geverifieerd zult zijn ({count}):**",
        "data_delete_more": "+nog {count}",
        "data_delete_ban_note": "Gegevens van globale bans worden bewaard om ze te handhaven en worden niet beïnvloed door dit commando. Zie het Privacybeleid.",
        "data_delete_confirm_button": "Mijn gegevens verwijderen",
        "data_delete_cancel_button": "Annuleren",
        "data_delete_none": "ℹ️ **Niets te verwijderen**\nO-SAVS heeft geen verificatiedossier voor je account.",
        "data_delete_none_banned": "ℹ️ **Niets te verwijderen**\nO-SAVS heeft geen verificatiedossier voor je account. Gegevens van globale bans worden bewaard om ze te handhaven en kunnen niet worden verwijderd met dit commando. Zie het Privacybeleid.",
        "data_delete_pending": "⚠️ **Al in afwachting**\nJe hebt al een openstaande verwijderingsbevestiging. Gebruik de knoppen of wacht tot deze verloopt.",
        "data_delete_cancelled": "✅ **Geannuleerd**\nEr is niets verwijderd.",
        "data_delete_expired": "⚠️ **Bevestiging verlopen**\nEr is niets verwijderd. Voer het commando opnieuw uit als je je gegevens alsnog wilt verwijderen.",
        "data_delete_working": "⏳ **Je gegevens worden verwijderd...**\nDit kan even duren als je veel servers met mij deelt.",
        "data_delete_done": "✅ **Gegevens verwijderd**\nJe O-SAVS-verificatiedossier is verwijderd en je geverifieerde rol is verwijderd in **{removed}** server(s).\nJe kunt je op elk moment opnieuw verifiëren via de knop Leeftijd verifiëren.",
        "data_delete_done_partial": "⚠️ **Gegevens verwijderd, sommige rollen blijven behouden**\nJe O-SAVS-verificatiedossier is verwijderd en je geverifieerde rol is verwijderd in **{removed}** server(s). Ik kon het niet verwijderen in: {servers}\nVraag de staf van die server om het te verwijderen. Je kunt je op elk moment opnieuw verifiëren via de knop Leeftijd verifiëren.",
        "data_delete_failed": "❌ **Er is iets misgegaan**\nJe gegevens konden niet worden verwijderd en er is niets gewijzigd. Probeer het opnieuw of neem contact met ons op via de supportserver {support}.",
        "invalid_title": "Ongeldige invoer!",
        "invalid_body": "Er kon geen geldig VRChat-gebruikers-ID worden herkend.\nPlak je **profiellink** (bijv. `https://vrchat.com/home/user/usr_...`) of het kale **gebruikers-ID** (`usr_...`).\nAls je denkt dat dit een fout is, kun je hulp krijgen op de supportserver {support}.\n\nJe invoer: `{input}`",
    },
    "pl": {
        "banned_discord": "❌ Twoje konto Discord zostało zablokowane przez zespół administracji O-SAVS.\nJeśli uważasz, że blokada została nałożona przez pomyłkę, możesz się odwołać, dołączając do serwera pomocy {support}.",
        "banned_vrchat": "❌ Twoje konto VRChat zostało zablokowane przez zespół administracji O-SAVS.\nJeśli uważasz, że blokada została nałożona przez pomyłkę, możesz się odwołać, dołączając do serwera pomocy {support}.",
        "linked_discord": "❌ Twoje konto Discord jest już połączone z identyfikatorem VRChat (`{vrc_id}`).\nJeśli chcesz odłączyć to konto, dołącz do serwera pomocy {support}.",
        "linked_vrchat": "❌ Konto VRChat (`{vrc_id}`) jest już połączone z innym użytkownikiem Discorda.",
        "fetch_failed": "❌ Nie udało się pobrać danych profilu VRChat. Sprawdź swój identyfikator użytkownika lub spróbuj ponownie później.",
        "code_missing": "❌ Kodu weryfikacyjnego **nie znaleziono** w opisie (bio) Twojego profilu VRChat. Upewnij się, że kod został wpisany poprawnie.",
        "not_age_verified": "❌ Twoje konto VRChat **nie ma zweryfikowanego wieku**. Wymagana jest oficjalna weryfikacja VRChat 18+.",
        "verified": "✅ **Weryfikacja zakończona!**\nTwój wiek został zweryfikowany na serwerze **{guild}** i zsynchronizowany ze wszystkimi kwalifikującymi się serwerami O-SAVS.\nMożesz teraz usunąć kod weryfikacyjny ze swojego profilu VRChat.",
        "linked": "✅ **Konto połączone!**\nTwoja weryfikacja wieku VRChat została zapisana globalnie. Jeśli rola na serwerze **{guild}** nie została przyznana, upewnij się, że spełniasz wymagania dotyczące ról.",
        "required_role": "❌ Musisz mieć rolę {role}, zanim zweryfikujesz swój wiek na tym serwerze.",
        "maintenance": "⚠️ **Prace konserwacyjne**\nO-SAVS jest obecnie w trakcie prac konserwacyjnych, więc weryfikacja wieku jest tymczasowo niedostępna.\nSpróbuj ponownie później. Aktualizacje publikujemy na serwerze pomocy {support}.",
        "data_delete_prompt": "⚠️ **Usunąć swoje dane?**\nSpowoduje to trwałe usunięcie Twojego rekordu weryfikacji O-SAVS i usunięcie roli zweryfikowanego z **każdego serwera, który wspólnie dzielem**. Stracisz dostęp do kanałów z ograniczeniem wiekowym na tych serwerach, dopóki ponownie się nie zweryfikujesz.\n\nTej operacji nie można cofnąć, ale możesz w każdej chwili zweryfikować się ponownie.",
        "data_delete_servers": "**Serwery, na których stracisz weryfikację ({count}):**",
        "data_delete_more": "+{count} więcej",
        "data_delete_ban_note": "Rejestry globalnych banów są zachowywane w celu ich egzekwowania i nie są objęte tym poleceniem. Zobacz Politykę Prywatności.",
        "data_delete_confirm_button": "Usuń moje dane",
        "data_delete_cancel_button": "Anuluj",
        "data_delete_none": "ℹ️ **Brak danych do usunięcia**\nO-SAVS nie posiada rekordu weryfikacji dla Twojego konta.",
        "data_delete_none_banned": "ℹ️ **Brak danych do usunięcia**\nO-SAVS nie posiada rekordu weryfikacji dla Twojego konta. Rejestry globalnych banów są zachowywane w celu ich egzekwowania i nie można ich usunąć za pomocą tego polecenia. Zobacz Politykę Prywatności.",
        "data_delete_pending": "⚠️ **Oczekiwanie na potwierdzenie**\nMasz już otwarte potwierdzenie usunięcia. Użyj jego przycisków lub poczekaj, aż wygaśnie.",
        "data_delete_cancelled": "✅ **Anulowano**\nNic nie zostało usunięte.",
        "data_delete_expired": "⚠️ **Potwierdzenie wygasło**\nNic nie zostało usunięte. Uruchom polecenie ponownie, jeśli nadal chcesz usunąć swoje dane.",
        "data_delete_working": "⏳ **Usuwanie danych...**\nTo może chwilę potrwać, jeśli dzielisz ze mną wiele serwerów.",
        "data_delete_done": "✅ **Dane usunięte**\nTwój rekord weryfikacji O-SAVS został usunięty, a rola zweryfikowanego została usunięta na **{removed}** serwerze(-ach).\nMożesz zweryfikować się ponownie w dowolnym momencie za pomocą przycisku Zweryfikuj wiek.",
        "data_delete_done_partial": "⚠️ **Dane usunięte, niektóre role pozostały**\nTwój rekord weryfikacji O-SAVS został usunięty, a rola zweryfikowanego została usunięta na **{removed}** serwerze(-ach). Nie udało się jej usunąć na: {servers}\nPoproś administrację tamtego serwera o jej usunięcie. Możesz zweryfikować się ponownie w dowolnym momencie za pomocą przycisku Zweryfikuj wiek.",
        "data_delete_failed": "❌ **Coś poszło nie tak**\nTwoje dane nie mogły zostać usunięte i nic nie zostało zmienione. Spróbuj ponownie lub skontaktuj się z nami na serwerze pomocy {support}.",
        "invalid_title": "Nieprawidłowe dane!",
        "invalid_body": "Nie wykryto prawidłowego identyfikatora użytkownika VRChat.\nWklej **link do swojego profilu** (np. `https://vrchat.com/home/user/usr_...`) lub sam **identyfikator użytkownika** (`usr_...`).\nJeśli uważasz, że to błąd, pomoc uzyskasz na serwerze pomocy {support}.\n\nWpisano: `{input}`",
    },
    "pt-BR": {
        "banned_discord": "❌ Sua conta do Discord foi banida pela equipe de administração do O-SAVS.\nSe você acredita que o banimento foi aplicado por engano, pode recorrer entrando no servidor de suporte {support}.",
        "banned_vrchat": "❌ Sua conta do VRChat foi banida pela equipe de administração do O-SAVS.\nSe você acredita que o banimento foi aplicado por engano, pode recorrer entrando no servidor de suporte {support}.",
        "linked_discord": "❌ Sua conta do Discord já está vinculada ao ID do VRChat (`{vrc_id}`).\nSe precisar desvincular esta conta, entre no servidor de suporte {support}.",
        "linked_vrchat": "❌ A conta do VRChat (`{vrc_id}`) já está vinculada a outro usuário do Discord.",
        "fetch_failed": "❌ Não foi possível obter os dados do perfil do VRChat. Verifique seu ID de usuário ou tente novamente mais tarde.",
        "code_missing": "❌ O código de verificação **não foi encontrado** na bio do seu VRChat. Confira se você o digitou corretamente.",
        "not_age_verified": "❌ Sua conta do VRChat **não tem a idade verificada**. A verificação oficial de 18+ do VRChat é obrigatória.",
        "verified": "✅ **Verificação concluída!**\nSua idade foi verificada em **{guild}** e sincronizada com todos os servidores elegíveis do O-SAVS.\nAgora você pode remover o código de verificação do seu perfil do VRChat.",
        "linked": "✅ **Conta vinculada!**\nSua verificação de idade do VRChat foi registrada globalmente. Se você não recebeu o cargo em **{guild}**, confira se atende aos pré-requisitos de cargo exigidos.",
        "required_role": "❌ Você precisa ter o cargo {role} antes de poder verificar sua idade neste servidor.",
        "maintenance": "⚠️ **Em manutenção**\nO O-SAVS está em manutenção no momento, então a verificação de idade está temporariamente indisponível.\nTente novamente mais tarde. As atualizações são publicadas no servidor de suporte {support}.",
        "data_delete_prompt": "⚠️ **Excluir seus dados?**\nIsso excluirá permanentemente seu registro de verificação do O-SAVS e removerá seu cargo de verificado de **todos os servidores que compartilhamos**. Você perderá o acesso a canais restritos por idade nesses servidores até se verificar novamente.\n\nIsso não pode ser desfeito, mas você pode se verificar novamente a qualquer momento.",
        "data_delete_servers": "**Servidores em que você perderá a verificação ({count}):**",
        "data_delete_more": "+{count} mais",
        "data_delete_ban_note": "Os registros de banimentos globais são mantidos para fazê-los cumprir e não são afetados por este comando. Consulte a Política de Privacidade.",
        "data_delete_confirm_button": "Excluir meus dados",
        "data_delete_cancel_button": "Cancelar",
        "data_delete_none": "ℹ️ **Nada para excluir**\nO O-SAVS não possui registro de verificação para a sua conta.",
        "data_delete_none_banned": "ℹ️ **Nada para excluir**\nO O-SAVS não possui registro de verificação para a sua conta. Os registros de banimentos globais são mantidos para fazê-los cumprir e não podem ser excluídos com este comando. Consulte a Política de Privacidade.",
        "data_delete_pending": "⚠️ **Aguardando confirmação**\nVocê já tem uma confirmação de exclusão aberta. Use os botões dela ou espere expirar.",
        "data_delete_cancelled": "✅ **Cancelado**\nNada foi excluído.",
        "data_delete_expired": "⚠️ **Confirmação expirada**\nNada foi excluído. Execute o comando novamente se ainda quiser excluir seus dados.",
        "data_delete_working": "⏳ **Excluindo seus dados...**\nIsso pode demorar um pouco se você compartilhar muitos servidores comigo.",
        "data_delete_done": "✅ **Dados excluídos**\nSeu registro de verificação do O-SAVS foi excluído e seu cargo de verificado foi removido em **{removed}** servidor(es).\nVocê pode se verificar novamente a qualquer momento com o botão Verificar idade.",
        "data_delete_done_partial": "⚠️ **Dados excluídos, alguns cargos permanecem**\nSeu registro de verificação do O-SAVS foi excluído e seu cargo de verificado foi removido em **{removed}** servidor(es). Não foi possível removê-lo em: {servers}\nPeça para a equipe daquele servidor removê-lo. Você pode se verificar novamente a qualquer momento com o botão Verificar idade.",
        "data_delete_failed": "❌ **Algo deu errado**\nSeus dados não puderam ser excluídos e nada foi alterado. Tente novamente ou entre em contato conosco no servidor de suporte {support}.",
        "invalid_title": "Entrada inválida!",
        "invalid_body": "Não foi possível detectar um ID de usuário do VRChat válido.\nCole o **link do seu perfil** (ex.: `https://vrchat.com/home/user/usr_...`) ou o **ID de usuário** (`usr_...`).\nSe você acha que isso é um erro, pode obter ajuda no servidor de suporte {support}.\n\nVocê digitou: `{input}`",
    },
    "ro": {
        "banned_discord": "❌ Contul tău de Discord a fost banat de echipa de administrare O-SAVS.\nDacă crezi că banul a fost aplicat din greșeală, poți face apel intrând pe serverul de suport {support}.",
        "banned_vrchat": "❌ Contul tău VRChat a fost banat de echipa de administrare O-SAVS.\nDacă crezi că banul a fost aplicat din greșeală, poți face apel intrând pe serverul de suport {support}.",
        "linked_discord": "❌ Contul tău de Discord este deja asociat cu ID-ul VRChat (`{vrc_id}`).\nDacă trebuie să dezasociezi acest cont, poți intra pe serverul de suport {support}.",
        "linked_vrchat": "❌ Contul VRChat (`{vrc_id}`) este deja asociat cu un alt utilizator Discord.",
        "fetch_failed": "❌ Nu s-au putut obține datele profilului VRChat. Verifică ID-ul de utilizator sau încearcă din nou mai târziu.",
        "code_missing": "❌ Codul de verificare **nu a fost găsit** în bio-ul tău VRChat. Asigură-te că l-ai introdus corect.",
        "not_age_verified": "❌ Contul tău VRChat **nu are vârsta verificată**. Este necesară verificarea oficială VRChat 18+.",
        "verified": "✅ **Verificare finalizată!**\nVârsta ta a fost verificată pe **{guild}** și sincronizată pe toate serverele O-SAVS eligibile.\nAcum poți elimina codul de verificare din profilul tău VRChat.",
        "linked": "✅ **Cont asociat!**\nVerificarea vârstei tale VRChat a fost înregistrată la nivel global. Dacă nu ai primit rolul pe **{guild}**, asigură-te că îndeplinești cerințele de rol necesare.",
        "required_role": "❌ Trebuie să ai rolul {role} înainte de a-ți putea verifica vârsta pe acest server.",
        "maintenance": "⚠️ **În mentenanță**\nO-SAVS este în mentenanță, așa că verificarea vârstei este temporar indisponibilă.\nÎncearcă din nou mai târziu. Actualizările sunt publicate pe serverul de suport {support}.",
        "data_delete_prompt": "⚠️ **Ștergi datele tale?**\nAceastă acțiune va șterge definitiv înregistrarea ta de verificare O-SAVS și îți va elimina rolul de verificat de pe **fiecare server pe care îl împărtășim**. Vei pierde accesul la canalele restricționate după vârstă de pe acele servere până când te vei verifica din nou.\n\nAcest lucru nu poate fi anulat, dar te poți verifica din nou oricând.",
        "data_delete_servers": "**Servere pe care nu vei mai fi verificat ({count}):**",
        "data_delete_more": "+încă {count}",
        "data_delete_ban_note": "Înregistrările banurilor globale sunt păstrate pentru a le aplica și nu sunt afectate de această comandă. Vezi Politica de confidențialitate.",
        "data_delete_confirm_button": "Șterge datele mele",
        "data_delete_cancel_button": "Anulează",
        "data_delete_none": "ℹ️ **Nimic de șters**\nO-SAVS nu are nicio înregistrare de verificare pentru contul tău.",
        "data_delete_none_banned": "ℹ️ **Nimic de șters**\nO-SAVS nu are nicio înregistrare de verificare pentru contul tău. Înregistrările banurilor globale sunt păstrate pentru a le aplica și nu pot fi șterse cu această comandă. Vezi Politica de confidențialitate.",
        "data_delete_pending": "⚠️ **Deja în așteptare**\nAi deja o confirmare de ștergere deschisă. Folosește-i butoanele sau așteaptă să expire.",
        "data_delete_cancelled": "✅ **Anulat**\nNu s-a șters nimic.",
        "data_delete_expired": "⚠️ **Confirmare expiratӑ**\nNu s-a șters nimic. Rulează comanda din nou dacă încă dorești să îți ștergi datele.",
        "data_delete_working": "⏳ **Se șterg datele tale...**\nAcest lucru poate dura puțin dacă împărtășești multe servere cu mine.",
        "data_delete_done": "✅ **Date șterse**\nÎnregistrarea ta de verificare O-SAVS a fost ștersă, iar rolul tău de verificat a fost eliminat de pe **{removed}** server(e).\nTe poți verifica din nou oricând cu butonul Verifică vârsta.",
        "data_delete_done_partial": "⚠️ **Date șterse, unele roluri rămân**\nÎnregistrarea ta de verificare O-SAVS a fost ștersă, iar rolul tău de verificat a fost eliminat de pe **{removed}** server(e). Nu l-am putut elimina în: {servers}\nCere personalului acelui server să îl elimine. Te poți verifica din nou oricând cu butonul Verifică vârsta.",
        "data_delete_failed": "❌ **Ceva nu a mers bine**\nDatele tale nu au putut fi șterse și nimic nu a fost modificat. Te rugăm să încerci din nou sau să ne contactezi pe serverul de suport {support}.",
        "invalid_title": "Date introduse nevalide!",
        "invalid_body": "Nu a putut fi detectat un ID de utilizator VRChat valid.\nLipește **linkul profilului tău** (de ex. `https://vrchat.com/home/user/usr_...`) sau **ID-ul de utilizator** (`usr_...`).\nDacă crezi că este o eroare, poți primi ajutor pe serverul de suport {support}.\n\nAi introdus: `{input}`",
    },
    "sv": {
        "banned_discord": "❌ Ditt Discord-konto har blivit bannat av administrationsteamet för O-SAVS.\nOm du tror att bannlysningen gjordes av misstag kan du överklaga genom att gå med i supportservern {support}.",
        "banned_vrchat": "❌ Ditt VRChat-konto har blivit bannat av administrationsteamet för O-SAVS.\nOm du tror att bannlysningen gjordes av misstag kan du överklaga genom att gå med i supportservern {support}.",
        "linked_discord": "❌ Ditt Discord-konto är redan länkat till VRChat-ID (`{vrc_id}`).\nOm du behöver avlänka kontot kan du gå med i supportservern {support}.",
        "linked_vrchat": "❌ VRChat-kontot (`{vrc_id}`) är redan länkat till en annan Discord-användare.",
        "fetch_failed": "❌ Det gick inte att hämta VRChat-profilens data. Kontrollera ditt användar-ID eller försök igen senare.",
        "code_missing": "❌ Verifieringskoden **hittades inte** i din VRChat-bio. Se till att du har skrivit in den rätt.",
        "not_age_verified": "❌ Ditt VRChat-konto är **inte åldersverifierat**. Officiell VRChat 18+-verifiering krävs.",
        "verified": "✅ **Verifieringen är klar!**\nDin ålder har verifierats på **{guild}** och synkroniserats med alla berättigade O-SAVS-servrar.\nDu kan nu ta bort verifieringskoden från din VRChat-profil.",
        "linked": "✅ **Kontot är länkat!**\nDin VRChat-åldersverifiering har registrerats globalt. Om du inte fick rollen på **{guild}**, kontrollera att du uppfyller de rollkrav som gäller.",
        "required_role": "❌ Du måste ha rollen {role} innan du kan åldersverifiera dig på den här servern.",
        "maintenance": "⚠️ **Underhåll pågår**\nO-SAVS genomgår just nu underhåll, så åldersverifiering är tillfälligt otillgänglig.\nFörsök igen senare. Uppdateringar publiceras på supportservern {support}.",
        "data_delete_prompt": "⚠️ **Radera dina uppgifter?**\nDetta kommer permanent att radera din O-SAVS-verifieringspost och ta bort din verifierade roll från **varje server vi delar**. Du kommer att förlora tillgången till åldersbegränsade kanaler på dessa servrar tills du verifierar dig igen.\n\nDetta kan inte ångras,但 du kan verifiera dig igen när som helst.",
        "data_delete_servers": "**Servrar där du kommer att avverifieras ({count}):**",
        "data_delete_more": "+{count} till",
        "data_delete_ban_note": "Register över globala bannlysningar sparas för att upprätthålla dem och påverkas inte av detta kommando. Se integritetspolicyn.",
        "data_delete_confirm_button": "Radera mina uppgifter",
        "data_delete_cancel_button": "Avbryt",
        "data_delete_none": "ℹ️ **Inget att radera**\nO-SAVS har ingen verifieringspost för ditt konto.",
        "data_delete_none_banned": "ℹ️ **Inget att radera**\nO-SAVS har ingen verifieringspost för ditt konto. Register över globala bannlysningar sparas för att upprätthålla dem och kan inte raderas med detta kommando. Se integritetspolicyn.",
        "data_delete_pending": "⚠️ **Redan väntande**\nDu har redan en raderingsbekräftelse öppen. Använd dess knappar eller vänta tills den löper ut.",
        "data_delete_cancelled": "✅ **Avbrutet**\nInget raderades.",
        "data_delete_expired": "⚠️ **Bekräftelsen har löpt ut**\nInget raderades. Kör kommandot igen om du fortfarande vill radera dina uppgifter.",
        "data_delete_working": "⏳ **Raderar dina uppgifter...**\nDetta kan ta en stund om du delar många servrar med mig.",
        "data_delete_done": "✅ **Uppgifter raderade**\nDin O-SAVS-verifieringspost har raderats och din verifierade roll togs bort på **{removed}** server(ar).\nDu kan verifiera dig igen när som helst med knappen Verifiera ålder.",
        "data_delete_done_partial": "⚠️ **Uppgifter raderade, vissa roller finns kvar**\nDin O-SAVS-verifieringspost har raderats och din verifierade roll togs bort på **{removed}** server(ar). Jag kunde inte ta bort den på: {servers}\nBe personalen på den servern att ta bort den. Du kan verifiera dig igen när som helst med knappen Verifiera ålder.",
        "data_delete_failed": "❌ **Något gick fel**\nDina uppgifter kunde inte raderas och inget ändrades. Försök igen eller kontakta oss på supportservern {support}.",
        "invalid_title": "Ogiltig inmatning!",
        "invalid_body": "Kunde inte hitta ett giltigt VRChat-användar-ID.\nKlistra in din **profillänk** (t.ex. `https://vrchat.com/home/user/usr_...`) eller själva **användar-ID:t** (`usr_...`).\nOm du tror att detta är ett fel kan du få hjälp på supportservern {support}.\n\nDu angav: `{input}`",
    },
    "vi": {
        "banned_discord": "❌ Tài khoản Discord của bạn đã bị đội ngũ quản trị O-SAVS cấm.\nNếu bạn cho rằng lệnh cấm này là nhầm lẫn, bạn có thể kháng nghị bằng cách tham gia máy chủ hỗ trợ {support}.",
        "banned_vrchat": "❌ Tài khoản VRChat của bạn đã bị đội ngũ quản trị O-SAVS cấm.\nNếu bạn cho rằng lệnh cấm này là nhầm lẫn, bạn có thể kháng nghị bằng cách tham gia máy chủ hỗ trợ {support}.",
        "linked_discord": "❌ Tài khoản Discord của bạn đã được liên kết với ID VRChat (`{vrc_id}`).\nNếu cần hủy liên kết tài khoản này, bạn có thể tham gia máy chủ hỗ trợ {support}.",
        "linked_vrchat": "❌ Tài khoản VRChat (`{vrc_id}`) đã được liên kết với một người dùng Discord khác.",
        "fetch_failed": "❌ Không thể lấy dữ liệu hồ sơ VRChat. Vui lòng kiểm tra ID người dùng của bạn hoặc thử lại sau.",
        "code_missing": "❌ Mã xác minh **không được tìm thấy** trong tiểu sử VRChat của bạn. Hãy đảm bảo bạn đã nhập đúng.",
        "not_age_verified": "❌ Tài khoản VRChat của bạn **chưa được xác minh độ tuổi**. Bắt buộc phải có xác minh 18+ chính thức của VRChat.",
        "verified": "✅ **Xác minh hoàn tất!**\nĐộ tuổi của bạn đã được xác minh trong **{guild}** và đồng bộ trên tất cả máy chủ O-SAVS đủ điều kiện.\nBây giờ bạn có thể xóa mã xác minh khỏi hồ sơ VRChat của mình.",
        "linked": "✅ **Đã liên kết tài khoản!**\nXác minh độ tuổi VRChat của bạn đã được ghi nhận trên toàn hệ thống. Nếu bạn chưa nhận được vai trò trong **{guild}**, hãy đảm bảo bạn đáp ứng các điều kiện vai trò bắt buộc.",
        "required_role": "❌ Bạn phải có vai trò {role} trước khi có thể xác minh độ tuổi trong máy chủ này.",
        "maintenance": "⚠️ **Đang bảo trì**\nO-SAVS hiện đang được bảo trì nên việc xác minh độ tuổi tạm thời không khả dụng.\nVui lòng thử lại sau. Các cập nhật được đăng trong máy chủ hỗ trợ {support}.",
        "data_delete_prompt": "⚠️ **Xóa dữ liệu của bạn?**\nThao tác này sẽ xóa vĩnh viễn bản ghi xác minh O-SAVS của bạn và xóa vai trò đã xác minh của bạn khỏi **mọi máy chủ chúng ta cùng tham gia**. Bạn sẽ mất quyền truy cập vào các kênh giới hạn độ tuổi ở các máy chủ đó cho đến khi xác minh lại.\n\nThao tác này không thể hoàn tác, nhưng bạn có thể xác minh lại bất kỳ lúc nào.",
        "data_delete_servers": "**Các máy chủ bạn sẽ bị hủy xác minh ({count}):**",
        "data_delete_more": "+{count} máy chủ khác",
        "data_delete_ban_note": "Các bản ghi cấm toàn cầu được giữ lại để thực thi và không bị ảnh hưởng bởi lệnh này. Xem Chính sách Quyền riêng tư.",
        "data_delete_confirm_button": "Xóa dữ liệu của tôi",
        "data_delete_cancel_button": "Hủy",
        "data_delete_none": "ℹ️ **Không có gì để xóa**\nO-SAVS không có bản ghi xác minh nào cho tài khoản của bạn.",
        "data_delete_none_banned": "ℹ️ **Không có gì để xóa**\nO-SAVS không có bản ghi xác minh nào cho tài khoản của bạn. Các bản ghi cấm toàn cầu được giữ lại để thực thi và không thể xóa bằng lệnh này. Xem Chính sách Quyền riêng tư.",
        "data_delete_pending": "⚠️ **Đang chờ xử lý**\nBạn đã có sẵn một xác nhận xóa đang mở. Hãy sử dụng các nút của nó hoặc đợi hết hạn.",
        "data_delete_cancelled": "✅ **Đã hủy**\nKhông có gì bị xóa.",
        "data_delete_expired": "⚠️ **Xác nhận đã hết hạn**\nKhông có gì bị xóa. Hãy chạy lại lệnh nếu bạn vẫn muốn xóa dữ liệu của mình.",
        "data_delete_working": "⏳ **Đang xóa dữ liệu của bạn...**\nViệc này có thể mất một chút thời gian nếu bạn dùng chung nhiều máy chủ với tôi.",
        "data_delete_done": "✅ **Đã xóa dữ liệu**\nBản ghi xác minh O-SAVS của bạn đã bị xóa và vai trò đã xác minh của bạn đã được gỡ bỏ ở **{removed}** máy chủ.\nBạn có thể xác minh lại bất cứ lúc nào bằng nút Xác minh độ tuổi.",
        "data_delete_done_partial": "⚠️ **Đã xóa dữ liệu, một số vai trò vẫn còn**\nBản ghi xác minh O-SAVS của bạn đã bị xóa và vai trò đã xác minh của bạn đã được gỡ bỏ ở **{removed}** máy chủ. Tôi không thể gỡ bỏ nó tại: {servers}\nHãy nhờ nhân viên của máy chủ đó gỡ bỏ. Bạn có thể xác minh lại bất cứ lúc nào bằng nút Xác minh độ tuổi.",
        "data_delete_failed": "❌ **Đã xảy ra lỗi**\nKhông thể xóa dữ liệu của bạn và không có gì thay đổi. Vui lòng thử lại hoặc liên hệ với chúng tôi trong máy chủ hỗ trợ {support}.",
        "invalid_title": "Dữ liệu nhập không hợp lệ!",
        "invalid_body": "Không thể nhận diện ID người dùng VRChat hợp lệ.\nHãy dán **liên kết hồ sơ** của bạn (ví dụ: `https://vrchat.com/home/user/usr_...`) hoặc **ID người dùng** thuần (`usr_...`).\nNếu bạn cho rằng đây là lỗi, bạn có thể nhận hỗ trợ trong máy chủ hỗ trợ {support}.\n\nBạn đã nhập: `{input}`",
    },
    "tr": {
        "banned_discord": "❌ Discord hesabın O-SAVS yönetim ekibi tarafından yasaklandı.\nBu yasağın hatalı verildiğini düşünüyorsan, {support} destek sunucusuna katılarak itiraz edebilirsin.",
        "banned_vrchat": "❌ VRChat hesabın O-SAVS yönetim ekibi tarafından yasaklandı.\nBu yasağın hatalı verildiğini düşünüyorsan, {support} destek sunucusuna katılarak itiraz edebilirsin.",
        "linked_discord": "❌ Discord hesabın zaten `{vrc_id}` VRChat kimliğine bağlı.\nBu hesabın bağlantısını kaldırman gerekiyorsa {support} destek sunucusuna katılabilirsin.",
        "linked_vrchat": "❌ `{vrc_id}` VRChat hesabı zaten başka bir Discord kullanıcısına bağlı.",
        "fetch_failed": "❌ VRChat profil verileri alınamadı. Lütfen kullanıcı kimliğini kontrol et veya daha sonra tekrar dene.",
        "code_missing": "❌ Doğrulama kodu VRChat biyografinde **bulunamadı**. Doğru girdiğinden emin ol.",
        "not_age_verified": "❌ VRChat hesabın **yaş doğrulamalı değil**. Resmî VRChat 18+ doğrulaması gereklidir.",
        "verified": "✅ **Doğrulama tamamlandı!**\nYaşın **{guild}** sunucusunda doğrulandı ve uygun tüm O-SAVS sunucularıyla senkronize edildi.\nArtık doğrulama kodunu VRChat profilinden kaldırabilirsin.",
        "linked": "✅ **Hesap bağlandı!**\nVRChat yaş doğrulaman küresel olarak kaydedildi. **{guild}** sunucusunda rolü almadıysan, gerekli rol ön koşullarını karşıladığından emin ol.",
        "required_role": "❌ Bu sunucuda yaşını doğrulayabilmek için önce {role} rolüne sahip olmalısın.",
        "maintenance": "⚠️ **Bakımda**\nO-SAVS şu anda bakımda olduğundan yaş doğrulaması geçici olarak kullanılamıyor.\nLütfen daha sonra tekrar dene. Güncellemeler {support} destek sunucusunda paylaşılır.",
        "data_delete_prompt": "⚠️ **Verilerini Sil?**\nBu işlem, O-SAVS doğrulama kaydını kalıcı olarak silecek ve ortak olduğumuz **her sunucudan** doğrulanmış rolünü kaldıracaktır. Tekrar doğrulama yapana kadar bu sunuculardaki yaş kısıtlamalı kanallara erişimin olmayacak.\n\nBu işlem geri alınamaz, ancak istediğin zaman tekrar doğrulama yapabilirsin.",
        "data_delete_servers": "**Doğrulamanın kaldırılacağı sunucular ({count}):**",
        "data_delete_more": "+{count} tane daha",
        "data_delete_ban_note": "Küresel yasak kayıtları, kuralları uygulamak amacıyla tutulur ve bu komuttan etkilenmez. Gizlilik Politikasına göz at.",
        "data_delete_confirm_button": "Verilerimi sil",
        "data_delete_cancel_button": "İptal",
        "data_delete_none": "ℹ️ **Silinecek bir şey yok**\nO-SAVS'te hesabına ait bir doğrulama kaydı bulunmuyor.",
        "data_delete_none_banned": "ℹ️ **Silinecek bir şey yok**\nO-SAVS'te hesabına ait bir doğrulama kaydı bulunmuyor. Küresel yasak kayıtları kuralları uygulamak için tutulur ve bu komutla silinemez. Gizlilik Politikasına göz at.",
        "data_delete_pending": "⚠️ **Zaten Beklemede**\nZaten açık bir silme onayınız var. Düğmelerini kullanın veya süresinin dolmasını bekleyin.",
        "data_delete_cancelled": "✅ **İptal edildi**\nHiçbir şey silinmedi.",
        "data_delete_expired": "⚠️ **Onay Süresi Doldu**\nHiçbir şey silinmedi. Verilerini hala silmek istiyorsan komutu tekrar çalıştır.",
        "data_delete_working": "⏳ **Verilerin Siliniyor...**\nBenimle çok fazla sunucu paylaşıyorsan bu biraz zaman alabilir.",
        "data_delete_done": "✅ **Veriler Silindi**\nO-SAVS doğrulama kaydın silindi ve **{removed}** sunucuda doğrulanmış rolün kaldırıldı.\nYaşı Doğrula düğmesini kullanarak istediğin zaman tekrar doğrulama yapabilirsin.",
        "data_delete_done_partial": "⚠️ **Veriler Silindi, Bazı Roller Kaldı**\nO-SAVS doğrulama kaydın silindi ve **{removed}** sunucuda doğrulanmış rolün kaldırıldı. Şuralarda kaldıramadım: {servers}\nO sunucunun yetkililerinden kaldırmasını iste. Yaşı Doğrula düğmesini kullanarak istediğin zaman tekrar doğrulama yapabilirsin.",
        "data_delete_failed": "❌ **Bir şeyler yanlış gitti**\nVerilerin silinemedi ve hiçbir şey değiştirilmedi. Lütfen tekrar dene veya {support} destek sunucusundan bize ulaş.",
        "invalid_title": "Geçersiz Giriş!",
        "invalid_body": "Geçerli bir VRChat kullanıcı kimliği algılanamadı.\nLütfen **profil bağlantını** (örn. `https://vrchat.com/home/user/usr_...`) veya düz **kullanıcı kimliğini** (`usr_...`) yapıştır.\nBunun bir hata olduğunu düşünüyorsan {support} destek sunucusundan yardım alabilirsin.\n\nGirdiğin değer: `{input}`",
    },
    "cs": {
        "banned_discord": "❌ Tvůj účet na Discordu byl zablokován administrátorským týmem O-SAVS.\nPokud se domníváš, že byl zákaz udělen omylem, můžeš se odvolat připojením na podpůrný server {support}.",
        "banned_vrchat": "❌ Tvůj účet ve VRChatu byl zablokován administrátorským týmem O-SAVS.\nPokud se domníváš, že byl zákaz udělen omylem, můžeš se odvolat připojením na podpůrný server {support}.",
        "linked_discord": "❌ Tvůj účet na Discordu je již propojen s VRChat ID (`{vrc_id}`).\nPokud potřebuješ tento účet odpojit, připoj se na podpůrný server {support}.",
        "linked_vrchat": "❌ Účet ve VRChatu (`{vrc_id}`) je již propojen s jiným uživatelem Discordu.",
        "fetch_failed": "❌ Nepodařilo se načíst data profilu VRChat. Zkontroluj své uživatelské ID nebo to zkus znovu později.",
        "code_missing": "❌ Ověřovací kód **nebyl nalezen** v bio tvého profilu ve VRChatu. Ujisti se, že byl zadán správně.",
        "not_age_verified": "❌ Tvůj účet ve VRChatu **nemá ověřený věk**. Je vyžadováno oficiální ověření VRChat 18+.",
        "verified": "✅ **Ověření dokončeno!**\nTvůj věk byl ověřen na serveru **{guild}** a synchronizován se všemi způsobilými servery O-SAVS.\nNyní můžeš ověřovací kód ze svého profilu ve VRChatu odstranit.",
        "linked": "✅ **Účet propojen!**\nTvé ověření věku ve VRChatu bylo zaznamenáno globálně. Pokud se ti na serveru **{guild}** role nepřidělila, ujisti se, že splňuješ všechny požadavky na role.",
        "required_role": "❌ Než si budeš moci na tomto serveru ověřit věk, musíš mít roli {role}.",
        "maintenance": "⚠️ **Probíhá údržba**\nO-SAVS je momentálně v údržbě, proto je ověření věku dočasně nedostupné.\nZkus to prosím později. Aktuality se zveřejňují na podpůrném serveru {support}.",
        "data_delete_prompt": "⚠️ **Smazat tvá data?**\nTímto trvale smažeš svůj záznam ověření O-SAVS a odebereš svou ověřenou roli ze **všech serverů, které sdílíme**. Ztratíš přístup ke kanálům s věkovým omezením na těchto serverech, dokud se znovu neověříš.\n\nToto nelze vrátit zpět, ale můžeš se kdykoli znovu ověřit.",
        "data_delete_servers": "**Servery, na kterých ti bude ověření zrušeno ({count}):**",
        "data_delete_more": "+{count} dalších",
        "data_delete_ban_note": "Záznamy globálních banů jsou uchovávány za účelem jejich vymáhání a tento příkaz se jich netýká. Viz Zásady ochrany osobních údajů.",
        "data_delete_confirm_button": "Smazat má data",
        "data_delete_cancel_button": "Zrušit",
        "data_delete_none": "ℹ️ **Nic ke smazání**\nO-SAVS nemá pro tvůj účet žádný záznam ověření.",
        "data_delete_none_banned": "ℹ️ **Nic ke smazání**\nO-SAVS nemá pro tvůj účet žádný záznam ověření. Záznamy globálních banů jsou uchovávány za účelem jejich vymáhání a nelze je smazat tímto příkazem. Viz Zásady ochrany osobních údajů.",
        "data_delete_pending": "⚠️ **Již probíhá čekání**\nJiž máš otevřené potvrzení o smazání. Použij jeho tlačítka nebo počkej, až vyprší.",
        "data_delete_cancelled": "✅ **Zrušeno**\nNic nebylo smazáno.",
        "data_delete_expired": "⚠️ **Platnost potvrzení vypršela**\nNic nebylo smazáno. Pokud chceš svá data stále smazat, spusť příkaz znovu.",
        "data_delete_working": "⏳ **Mazání tvých dat...**\nMůže to chvíli trvat, pokud se mnou sdílíš mnoho serverů.",
        "data_delete_done": "✅ **Data smazána**\nTvůj záznam ověření O-SAVS byl smazán a tvá ověřená role byla odebrána na **{removed}** serveru(-ech).\nMůžeš se kdykoli znovu ověřit pomocí tlačítka Ověřit věk.",
        "data_delete_done_partial": "⚠️ **Data smazána, některé role zůstaly**\nTvůj záznam ověření O-SAVS byl smazán a tvá ověřená role byla odebrána na **{removed}** serveru(-ech). Nepodařilo se mi ji odebrat na: {servers}\nPožádej personál daného serveru o její odstranění. Můžeš se kdykoli znovu ověřit pomocí tlačítka Ověřit věk.",
        "data_delete_failed": "❌ **Něco se pokazilo**\nTvá data se nepodařilo smazat a nic nebylo změněno. Zkus to prosím znovu nebo nás kontaktuj na podpůrném serveru {support}.",
        "invalid_title": "Neplatný vstup!",
        "invalid_body": "Nepodařilo se rozpoznat platné uživatelské ID VRChat.\nVlož **odkaz na svůj profil** (např. `https://vrchat.com/home/user/usr_...`) nebo samotné **uživatelské ID** (`usr_...`).\nPokud se domníváš, že jde o chybu, pomoc získáš na podpůrném serveru {support}.\n\nZadáno: `{input}`",
    },
    "ru": {
        "banned_discord": "❌ Ваш аккаунт Discord был заблокирован командой администрации O-SAVS.\nЕсли вы считаете, что блокировка была выдана по ошибке, вы можете подать апелляцию, присоединившись к серверу поддержки {support}.",
        "banned_vrchat": "❌ Ваш аккаунт VRChat был заблокирован командой администрации O-SAVS.\nЕсли вы считаете, что блокировка была выдана по ошибке, вы можете подать апелляцию, присоединившись к серверу поддержки {support}.",
        "linked_discord": "❌ Ваш аккаунт Discord уже привязан к VRChat ID (`{vrc_id}`).\nЕсли вам нужно отвязать этот аккаунт, присоединитесь к серверу поддержки {support}.",
        "linked_vrchat": "❌ Аккаунт VRChat (`{vrc_id}`) уже привязан к другому пользователю Discord.",
        "fetch_failed": "❌ Не удалось получить данные профиля VRChat. Проверьте свой ID пользователя или повторите попытку позже.",
        "code_missing": "❌ Код подтверждения **не найден** в описании (bio) вашего профиля VRChat. Убедитесь, что вы ввели его правильно.",
        "not_age_verified": "❌ Возраст вашего аккаунта VRChat **не подтверждён**. Требуется официальное подтверждение возраста 18+ в VRChat.",
        "verified": "✅ **Верификация завершена!**\nВаш возраст подтверждён на сервере **{guild}** и синхронизирован со всеми подходящими серверами O-SAVS.\nТеперь вы можете удалить код подтверждения из своего профиля VRChat.",
        "linked": "✅ **Аккаунт привязан!**\nПодтверждение вашего возраста в VRChat сохранено глобально. Если вы не получили роль на сервере **{guild}**, убедитесь, что вы выполняете все требования к ролям.",
        "required_role": "❌ Чтобы подтвердить возраст на этом сервере, вам необходима роль {role}.",
        "maintenance": "⚠️ **Технические работы**\nO-SAVS сейчас на техническом обслуживании, поэтому подтверждение возраста временно недоступно.\nПопробуйте позже. Обновления публикуются на сервере поддержки {support}.",
        "data_delete_prompt": "⚠️ **Удалить ваши данные?**\nЭто навсегда удалит вашу запись верификации O-SAVS и снимет вашу верифицированную роль со **всех общих серверов**. Вы потеряете доступ к каналам с возрастными ограничениями на этих серверах, пока не пройдёте верификацию заново.\n\nЭто действие необратимо, но вы можете пройти верификацию в любой момент.",
        "data_delete_servers": "**Серверы, на которых будет снята верификация ({count}):**",
        "data_delete_more": "+ещё {count}",
        "data_delete_ban_note": "Записи о глобальных блокировках сохраняются для их соблюдения и не затрагиваются этой командой. См. Политику конфиденциальности.",
        "data_delete_confirm_button": "Удалить мои данные",
        "data_delete_cancel_button": "Отмена",
        "data_delete_none": "ℹ️ **Нечего удалять**\nУ O-SAVS нет записей верификации для вашего аккаунта.",
        "data_delete_none_banned": "ℹ️ **Нечего удалять**\nУ O-SAVS нет записей верификации для вашего аккаунта. Записи о глобальных блокировках сохраняются для их соблюдения и не могут быть удалены этой командой. См. Политику конфиденциальности.",
        "data_delete_pending": "⚠️ **Уже ожидается подтверждение**\nУ вас уже открыто подтверждение удаления. Воспользуйтесь его кнопками или дождитесь истечения срока.",
        "data_delete_cancelled": "✅ **Отменено**\nНичего не было удалено.",
        "data_delete_expired": "⚠️ **Срок подтверждения истёк**\nНичего не было удалено. Запустите команду снова, если всё ещё хотите удалить свои данные.",
        "data_delete_working": "⏳ **Удаление ваших данных...**\nЭто может занять некоторое время, если вы делите со мной много серверов.",
        "data_delete_done": "✅ **Данные удалены**\nВаша запись верификации O-SAVS была удалена, а верифицированная роль снята на **{removed}** сервере(-ах).\nВы можете пройти верификацию заново в любое время с помощью кнопки Подтвердить возраст.",
        "data_delete_done_partial": "⚠️ **Данные удалены, некоторые роли остались**\nВаша запись верификации O-SAVS была удалена, а верифицированная роль снята на **{removed}** сервере(-ах). Мне не удалось снять её на: {servers}\nПопросите администрацию этого сервера удалить её. Вы можете пройти верификацию заново в любое время с помощью кнопки Подтвердить возраст.",
        "data_delete_failed": "❌ **Что-то пошло не так**\nВаши данные не удалось удалить, ничего не изменилось. Пожалуйста, повторите попытку или обратитесь на сервер поддержки {support}.",
        "invalid_title": "Неверный ввод!",
        "invalid_body": "Не удалось найти корректный ID пользователя VRChat.\nВставьте **ссылку на свой профиль** (например, `https://vrchat.com/home/user/usr_...`) или сам **ID пользователя** (`usr_...`).\nЕсли вы считаете, что это ошибка, вы можете получить помощь на сервере поддержки {support}.\n\nВы ввели: `{input}`",
    },
    "uk": {
        "banned_discord": "❌ Ваш обліковий запис Discord було заблоковано командою адміністрації O-SAVS.\nЯкщо ви вважаєте, що блокування видали помилково, ви можете подати апеляцію, приєднавшись до сервера підтримки {support}.",
        "banned_vrchat": "❌ Ваш обліковий запис VRChat було заблоковано командою адміністрації O-SAVS.\nЯкщо ви вважаєте, що блокування видали помилково, ви можете подати апеляцію, приєднавшись до сервера підтримки {support}.",
        "linked_discord": "❌ Ваш обліковий запис Discord уже прив’язано до VRChat ID (`{vrc_id}`).\nЯкщо потрібно відв’язати цей обліковий запис, приєднайтеся до сервера підтримки {support}.",
        "linked_vrchat": "❌ Обліковий запис VRChat (`{vrc_id}`) уже прив’язано до іншого користувача Discord.",
        "fetch_failed": "❌ Не вдалося отримати дані профілю VRChat. Перевірте свій ID користувача або спробуйте пізніше.",
        "code_missing": "❌ Код підтвердження **не знайдено** в описі (bio) вашого профілю VRChat. Переконайтеся, що ви ввели його правильно.",
        "not_age_verified": "❌ Вік вашого облікового запису VRChat **не підтверджено**. Потрібне офіційне підтвердження віку 18+ у VRChat.",
        "verified": "✅ **Верифікацію завершено!**\nВаш вік підтверджено на сервері **{guild}** і синхронізовано з усіма відповідними серверами O-SAVS.\nТепер ви можете видалити код підтвердження зі свого профілю VRChat.",
        "linked": "✅ **Обліковий запис прив’язано!**\nПідтвердження вашого віку у VRChat збережено глобально. Якщо ви не отримали роль на сервері **{guild}**, переконайтеся, що виконуєте всі вимоги до ролей.",
        "required_role": "❌ Щоб підтвердити вік на цьому сервері, вам потрібна роль {role}.",
        "maintenance": "⚠️ **Технічне обслуговування**\nO-SAVS зараз на технічному обслуговуванні, тож підтвердження віку тимчасово недоступне.\nСпробуйте пізніше. Оновлення публікуються на сервері підтримки {support}.",
        "data_delete_prompt": "⚠️ **Видалити ваші дані?**\nЦе назавжди видалить ваш запис верифікації O-SAVS і зніме вашу верифіковану роль з **усіх спільних серверів**. Ви втратите доступ до каналів із віковими обмеженнями на цих серверах, поки не пройдете верифікацію знову.\n\nЦю дію неможливо скасувати, але ви можете пройти верифікацію в будь-який момент.",
        "data_delete_servers": "**Сервери, на яких буде знято верифікацію ({count}):**",
        "data_delete_more": "+ще {count}",
        "data_delete_ban_note": "Записи про глобальні блокування зберігаються для їх дотримання і не змінюються цією командою. Див. Політику конфіденційності.",
        "data_delete_confirm_button": "Видалити мої дані",
        "data_delete_cancel_button": "Скасувати",
        "data_delete_none": "ℹ️ **Нічого видаляти**\nУ O-SAVS немає запису верифікації для вашого облікового запису.",
        "data_delete_none_banned": "ℹ️ **Нічого видаляти**\nУ O-SAVS немає запису верифікації для вашого облікового запису. Записи про глобальні блокування зберігаються для їх дотримання і не можуть бути видалені цією командою. Див. Політику конфіденційності.",
        "data_delete_pending": "⚠️ **Уже очікується підтвердження**\nУ вас уже відкрите підтвердження видалення. Скористайтеся його кнопками або дочекайтеся закінчення терміну.",
        "data_delete_cancelled": "✅ **Скасовано**\nНічого не було видалено.",
        "data_delete_expired": "⚠️ **Термін підтвердження закінчився**\nНічого не было видалено. Запустіть команду знову, якщо ви все ще хочете видалити свої дані.",
        "data_delete_working": "⏳ **Видалення ваших даних...**\nЦе може зайняти деякий час, якщо ви маєте зі мною багато спільних серверів.",
        "data_delete_done": "✅ **Дані видалено**\nВаш запис верифікації O-SAVS було видалено, а верифіковану роль знято на **{removed}** сервері(-ах).\nВи можете пройти верифікацію знову в будь-який час за допомогою кнопки Підтвердити вік.",
        "data_delete_done_partial": "⚠️ **Дані видалено, деякі ролі залишилися**\nВаш запис верифікації O-SAVS було видалено, а верифіковану роль знято на **{removed}** сервері(-ах). Мені не вдалося зняти її на: {servers}\nПопросіть адміністрацію цього сервера видалити її. Ви можете пройти верифікацію знову в будь-який час за допомогою кнопки Підтвердити вік.",
        "data_delete_failed": "❌ **Щось пішло не так**\nВаші дані не вдалося видалити, нічого не було змінено. Спробуйте ще раз або зверніться до сервера підтримки {support}.",
        "invalid_title": "Неправильне введення!",
        "invalid_body": "Не вдалося знайти дійсний ID користувача VRChat.\nВставте **посилання на свій профіль** (наприклад, `https://vrchat.com/home/user/usr_...`) або сам **ID користувача** (`usr_...`).\nЯкщо ви вважаєте, що це помилка, ви можете отримати допомогу на сервері підтримки {support}.\n\nВи ввели: `{input}`",
    },
    "th": {
        "banned_discord": "❌ บัญชี Discord ของคุณถูกทีมผู้ดูแล O-SAVS แบนแล้ว\nหากคุณเชื่อว่าการแบนนี้เกิดขึ้นโดยผิดพลาด คุณสามารถอุทธรณ์ได้โดยเข้าร่วมเซิร์ฟเวอร์ซัพพอร์ต {support}",
        "banned_vrchat": "❌ บัญชี VRChat ของคุณถูกทีมผู้ดูแล O-SAVS แบนแล้ว\nหากคุณเชื่อว่าการแบนนี้เกิดขึ้นโดยผิดพลาด คุณสามารถอุทธรณ์ได้โดยเข้าร่วมเซิร์ฟเวอร์ซัพพอร์ต {support}",
        "linked_discord": "❌ บัญชี Discord ของคุณเชื่อมต่อกับ VRChat ID (`{vrc_id}`) อยู่แล้ว\nหากต้องการยกเลิกการเชื่อมต่อบัญชีนี้ คุณสามารถเข้าร่วมเซิร์ฟเวอร์ซัพพอร์ต {support}",
        "linked_vrchat": "❌ บัญชี VRChat (`{vrc_id}`) เชื่อมต่อกับผู้ใช้ Discord คนอื่นอยู่แล้ว",
        "fetch_failed": "❌ ไม่สามารถดึงข้อมูลโปรไฟล์ VRChat ได้ โปรดตรวจสอบ User ID ของคุณ หรือลองใหม่อีกครั้งภายหลัง",
        "code_missing": "❌ **ไม่พบ**รหัสยืนยันในประวัติย่อ (bio) VRChat ของคุณ โปรดตรวจสอบว่ากรอกถูกต้องแล้ว",
        "not_age_verified": "❌ บัญชี VRChat ของคุณ**ยังไม่ผ่านการยืนยันอายุ** ต้องมีการยืนยันอายุ 18+ อย่างเป็นทางการของ VRChat",
        "verified": "✅ **ยืนยันเสร็จสมบูรณ์!**\nอายุของคุณได้รับการยืนยันใน **{guild}** และซิงค์ไปยังเซิร์ฟเวอร์ O-SAVS ที่มีสิทธิ์ทั้งหมดแล้ว\nตอนนี้คุณสามารถลบรหัสยืนยันออกจากโปรไฟล์ VRChat ของคุณได้",
        "linked": "✅ **เชื่อมต่อบัญชีแล้ว!**\nการยืนยันอายุ VRChat ของคุณถูกบันทึกแบบสากลแล้ว หากคุณไม่ได้รับบทบาทใน **{guild}** โปรดตรวจสอบว่าคุณมีคุณสมบัติตรงตามข้อกำหนดด้านบทบาท",
        "required_role": "❌ คุณต้องมีบทบาท {role} ก่อนจึงจะยืนยันอายุในเซิร์ฟเวอร์นี้ได้",
        "maintenance": "⚠️ **อยู่ระหว่างการบำรุงรักษา**\nขณะนี้ O-SAVS อยู่ระหว่างการบำรุงรักษา จึงไม่สามารถยืนยันอายุได้ชั่วคราว\nโปรดลองใหม่อีกครั้งภายหลัง ข่าวสารอัปเดตจะโพสต์ในเซิร์ฟเวอร์ซัพพอร์ต {support}",
        "data_delete_prompt": "⚠️ **ต้องการลบข้อมูลของคุณใช่หรือไม่?**\nการดำเนินการนี้จะลบข้อมูลการยืนยันตัวตน O-SAVS ของคุณอย่างถาวร และลดยศที่ยืนยันแล้วของคุณออกจาก **ทุกเซิร์ฟเวอร์ที่เรามีร่วมกัน** คุณจะสูญเสียการเข้าถึงห้องที่มีการจำกัดอายุในเซิร์ฟเวอร์เหล่านั้นจนกว่าคุณจะยืนยันตัวตนอีกครั้ง\n\nการกระทำนี้ไม่สามารถย้อนกลับได้ แต่คุณสามารถยืนยันตัวตนใหม่อีกครั้งได้ตลอดเวลา",
        "data_delete_servers": "**เซิร์ฟเวอร์ที่คุณจะถูกยกเลิกการยืนยัน ({count}):**",
        "data_delete_more": "+อีก {count} เซิร์ฟเวอร์",
        "data_delete_ban_note": "บันทึกการแบนระดับโลกจะถูกเก็บไว้เพื่อบังคับใช้และจะไม่ได้รับผลกระทบจากคำสั่งนี้ ดูนโยบายความเป็นส่วนตัว",
        "data_delete_confirm_button": "ลบข้อมูลของฉัน",
        "data_delete_cancel_button": "ยกเลิก",
        "data_delete_none": "ℹ️ **ไม่มีข้อมูลให้ลบ**\nO-SAVS ไม่มีบันทึกการยืนยันตัวตนสำหรับบัญชีของคุณ",
        "data_delete_none_banned": "ℹ️ **ไม่มีข้อมูลให้ลบ**\nO-SAVS ไม่มีบันทึกการยืนยันตัวตนสำหรับบัญชีของคุณ บันทึกการแบนระดับโลกจะถูกเก็บไว้เพื่อบังคับใช้และไม่สามารถลบได้ด้วยคำสั่งนี้ ดูนโยบายความเป็นส่วนตัว",
        "data_delete_pending": "⚠️ **รอดำเนินการอยู่แล้ว**\nคุณมีการยืนยันการลบที่เปิดค้างไว้แล้ว โปรดใช้ปุ่มของมันหรือรอให้หมดอายุ",
        "data_delete_cancelled": "✅ **ยกเลิกแล้ว**\nไม่มีการลบข้อมูลใดๆ",
        "data_delete_expired": "⚠️ **การยืนยันหมดอายุ**\nไม่มีการลบข้อมูลใดๆ โปรดรันคำสั่งอีกครั้งหากคุณยังต้องการลบข้อมูลของคุณ",
        "data_delete_working": "⏳ **กำลังลบข้อมูลของคุณ...**\nขั้นตอนนี้อาจใช้เวลาสักครู่หากคุณใช้เซิร์ฟเวอร์ร่วมกับฉันเป็นจำนวนมาก",
        "data_delete_done": "✅ **ลบข้อมูลสำเร็จ**\nบันทึกการยืนยันตัวตน O-SAVS ของคุณถูกลบแล้ว และยศที่ยืนยันแล้วของคุณถูกถอดออกใน **{removed}** เซิร์ฟเวอร์\nคุณสามารถยืนยันตัวตนใหม่ได้ตลอดเวลาด้วยปุ่ม ยืนยันอายุ",
        "data_delete_done_partial": "⚠️ **ลบข้อมูลแล้ว แต่ยังมีบางยศเหลืออยู่**\nบันทึกการยืนยันตัวตน O-SAVS ของคุณถูกลบแล้ว และยศที่ยืนยันแล้วของคุณถูกถอดออกใน **{removed}** เซิร์ฟเวอร์ แต่ฉันไม่สามารถถอดออกได้ใน: {servers}\nโปรดขอให้ทีมงานของเซิร์ฟเวอร์นั้นช่วยถอดออก คุณสามารถยืนยันตัวตนใหม่ได้ตลอดเวลาด้วยปุ่ม ยืนยันอายุ",
        "data_delete_failed": "❌ **เกิดข้อผิดพลาดบางอย่าง**\nไม่สามารถลบข้อมูลของคุณได้และไม่มีการเปลี่ยนแปลงใดๆ โปรดลองอีกครั้งหรือติดต่อเราได้ที่เซิร์ฟเวอร์ซัพพอร์ต {support}",
        "invalid_title": "ข้อมูลที่ป้อนไม่ถูกต้อง!",
        "invalid_body": "ตรวจไม่พบ VRChat User ID ที่ถูกต้อง\nโปรดวาง**ลิงก์โปรไฟล์**ของคุณ (เช่น `https://vrchat.com/home/user/usr_...`) หรือ **User ID** โดยตรง (`usr_...`)\nหากคุณคิดว่าเป็นข้อผิดพลาด สามารถขอความช่วยเหลือได้ที่เซิร์ฟเวอร์ซัพพอร์ต {support}\n\nสิ่งที่คุณป้อน: `{input}`",
    },
    "zh-CN": {
        "banned_discord": "❌ 你的 Discord 账号已被 O-SAVS 管理团队封禁。\n如果你认为此次封禁有误，可以加入 {support} 支持服务器进行申诉。",
        "banned_vrchat": "❌ 你的 VRChat 账号已被 O-SAVS 管理团队封禁。\n如果你认为此次封禁有误，可以加入 {support} 支持服务器进行申诉。",
        "linked_discord": "❌ 你的 Discord 账号已绑定 VRChat ID（`{vrc_id}`）。\n如需解除绑定，可以加入 {support} 支持服务器。",
        "linked_vrchat": "❌ VRChat 账号（`{vrc_id}`）已绑定到另一个 Discord 用户。",
        "fetch_failed": "❌ 获取 VRChat 个人资料数据失败。请检查你的用户 ID，或稍后再试。",
        "code_missing": "❌ 在你的 VRChat 简介中**未找到**验证码。请确认你输入无误。",
        "not_age_verified": "❌ 你的 VRChat 账号**尚未通过年龄验证**。必须完成 VRChat 官方的 18+ 验证。",
        "verified": "✅ **验证完成！**\n你已在 **{guild}** 通过年龄验证，并已同步到所有符合条件的 O-SAVS 服务器。\n现在你可以从 VRChat 个人资料中删除验证码了。",
        "linked": "✅ **账号已绑定！**\n你的 VRChat 年龄验证已全局记录。如果你没有在 **{guild}** 获得身份组，请确认你满足所需的身份组前置条件。",
        "required_role": "❌ 你需要先拥有 {role} 身份组，才能在此服务器进行年龄验证。",
        "maintenance": "⚠️ **维护中**\nO-SAVS 目前正在维护，因此年龄验证暂时不可用。\n请稍后再试。更新会发布在 {support} 支持服务器中。",
        "data_delete_prompt": "⚠️ **删除你的数据？**\n这将会永久删除你的 O-SAVS 验证记录，并从我们共同所在的**所有服务器**中移除你的已验证身份组。在重新验证之前，你将失去在这些服务器中访问年龄限制频道的权限。\n\n此操作无法撤销，但你随时可以重新验证。",
        "data_delete_servers": "**将被取消验证的服务器 ({count})：**",
        "data_delete_more": "+另外 {count} 个",
        "data_delete_ban_note": "全局封禁记录会被保留以执行封禁，不受此命令影响。请参阅隐私政策。",
        "data_delete_confirm_button": "删除我的数据",
        "data_delete_cancel_button": "取消",
        "data_delete_none": "ℹ️ **没有可删除的内容**\nO-SAVS 中没有与你的账号关联的验证记录。",
        "data_delete_none_banned": "ℹ️ **没有可删除的内容**\nO-SAVS 中没有与你的账号关联的验证记录。全局封禁记录会被保留以执行封禁，无法通过此命令删除。请参阅隐私政策。",
        "data_delete_pending": "⚠️ **已有待处理请求**\n你已经有一个打开的删除确认提示。请使用其按钮，或等待其过期。",
        "data_delete_cancelled": "✅ **已取消**\n未删除任何内容。",
        "data_delete_expired": "⚠️ **确认已过期**\n未删除任何内容。如果你仍想删除数据，请重新运行此命令。",
        "data_delete_working": "⏳ **正在删除你的数据...**\n如果你与我有许多共同服务器，这可能需要一点时间。",
        "data_delete_done": "✅ **数据已删除**\n你的 O-SAVS 验证记录已被删除，并且你的已验证身份组已在 **{removed}** 个服务器中被移除。\n你可以随时通过“验证年龄”按钮重新验证。",
        "data_delete_done_partial": "⚠️ **数据已删除，部分身份组仍然保留**\n你的 O-SAVS 验证记录已被删除，并且你的已验证身份组已在 **{removed}** 个服务器中被移除。但在以下服务器中无法移除：{servers}\n请联系该服务器的管理人员手动移除。你可以随时通过“验证年龄”按钮重新验证。",
        "data_delete_failed": "❌ **出错了**\n你的数据无法被删除，未作任何更改。请重试，或在 {support} 支持服务器中联系我们。",
        "invalid_title": "输入无效！",
        "invalid_body": "未能识别出有效的 VRChat 用户 ID。\n请粘贴你的**个人资料链接**（例如 `https://vrchat.com/home/user/usr_...`）或直接粘贴**用户 ID**（`usr_...`）。\n如果你认为这是错误，可以在 {support} 支持服务器获取帮助。\n\n你输入的内容：`{input}`",
    },
    "zh-TW": {
        "banned_discord": "❌ 你的 Discord 帳號已被 O-SAVS 管理團隊封鎖。\n如果你認為此次封鎖有誤，可以加入 {support} 支援伺服器提出申訴。",
        "banned_vrchat": "❌ 你的 VRChat 帳號已被 O-SAVS 管理團隊封鎖。\n如果你認為此次封鎖有誤，可以加入 {support} 支援伺服器提出申訴。",
        "linked_discord": "❌ 你的 Discord 帳號已綁定 VRChat ID（`{vrc_id}`）。\n如需解除綁定，可以加入 {support} 支援伺服器。",
        "linked_vrchat": "❌ VRChat 帳號（`{vrc_id}`）已綁定到另一位 Discord 使用者。",
        "fetch_failed": "❌ 無法取得 VRChat 個人檔案資料。請檢查你的使用者 ID，或稍後再試。",
        "code_missing": "❌ 在你的 VRChat 個人簡介中**找不到**驗證碼。請確認你輸入無誤。",
        "not_age_verified": "❌ 你的 VRChat 帳號**尚未通過年齡驗證**。必須完成 VRChat 官方的 18+ 驗證。",
        "verified": "✅ **驗證完成！**\n你已在 **{guild}** 通過年齡驗證，並已同步到所有符合資格的 O-SAVS 伺服器。\n現在你可以從 VRChat 個人檔案中移除驗證碼了。",
        "linked": "✅ **帳號已綁定！**\n你的 VRChat 年齡驗證已全域記錄。如果你沒有在 **{guild}** 獲得身分組，請確認你符合所需的身分組先決條件。",
        "required_role": "❌ 你需要先擁有 {role} 身分組，才能在此伺服器進行年齡驗證。",
        "maintenance": "⚠️ **維護中**\nO-SAVS 目前正在維護，因此年齡驗證暫時無法使用。\n請稍後再試。更新會發布在 {support} 支援伺服器中。",
        "data_delete_prompt": "⚠️ **刪除你的資料？**\n這將會永久刪除你的 O-SAVS 驗證記錄，並從我們共同所在的**所有伺服器**中移除你的已驗證身分組。在重新驗證之前，你將失去在這些伺服器中存取年齡限制頻道的權限。\n\n此操作無法復原，但你隨時可以重新驗證。",
        "data_delete_servers": "**將被取消驗證的伺服器 ({count})：**",
        "data_delete_more": "+另外 {count} 個",
        "data_delete_ban_note": "全域封鎖記錄會被保留以執行封鎖，不受此指令影響。請參閱隱私權政策。",
        "data_delete_confirm_button": "刪除我的資料",
        "data_delete_cancel_button": "取消",
        "data_delete_none": "ℹ️ **沒有可刪除的內容**\nO-SAVS 中沒有與你的帳號關聯的驗證記錄。",
        "data_delete_none_banned": "ℹ️ **沒有可刪除的內容**\nO-SAVS 中沒有與你的帳號關聯的驗證記錄。全域封鎖記錄會被保留以執行封鎖，無法透過此指令刪除。請參閱隱私權政策。",
        "data_delete_pending": "⚠️ **已有待處理請求**\n你已經有一個開啟中的刪除確認提示。請使用它的按鈕，或等待其逾期。",
        "data_delete_cancelled": "✅ **已取消**\n未刪除任何內容。",
        "data_delete_expired": "⚠️ **確認已逾期**\n未刪除任何內容。如果你仍想刪除資料，請重新執行此指令。",
        "data_delete_working": "⏳ **正在刪除你的資料...**\n如果你與我有許多共同伺服器，這可能需要一點時間。",
        "data_delete_done": "✅ **資料已刪除**\n你的 O-SAVS 驗證記錄已被刪除，且你的已驗證身分組已在 **{removed}** 個伺服器中被移除。\n你可以隨時透過「驗證年齡」按鈕重新驗證。",
        "data_delete_done_partial": "⚠️ **資料已刪除，部分身分組仍然保留**\n你的 O-SAVS 驗證記錄已被刪除，且你的已驗證身分組已在 **{removed}** 個伺服器中被移除。但在以下伺服器中無法移除：{servers}\n請聯絡該伺服器的管理人員手動移除。你可以隨時透過「驗證年齡」按鈕重新驗證。",
        "data_delete_failed": "❌ **出錯了**\n你的資料無法被刪除，未作任何更改。請重試，或在 {support} 支援伺服器中聯絡我們。",
        "invalid_title": "輸入無效！",
        "invalid_body": "無法辨識出有效的 VRChat 使用者 ID。\n請貼上你的**個人檔案連結**（例如 `https://vrchat.com/home/user/usr_...`）或直接貼上**使用者 ID**（`usr_...`）。\n如果你認為這是錯誤，可以在 {support} 支援伺服器取得協助。\n\n你輸入的內容：`{input}`",
    },
    "ja": {
        "banned_discord": "❌ あなたの Discord アカウントは O-SAVS の管理チームによって BAN されています。\n誤って BAN されたと思われる場合は、サポートサーバー {support} に参加して異議を申し立てることができます。",
        "banned_vrchat": "❌ あなたの VRChat アカウントは O-SAVS の管理チームによって BAN されています。\n誤って BAN されたと思われる場合は、サポートサーバー {support} に参加して異議を申し立てることができます。",
        "linked_discord": "❌ あなたの Discord アカウントはすでに VRChat ID（`{vrc_id}`）と連携されています。\n連携を解除する必要がある場合は、サポートサーバー {support} に参加してください。",
        "linked_vrchat": "❌ VRChat アカウント（`{vrc_id}`）はすでに別の Discord ユーザーと連携されています。",
        "fetch_failed": "❌ VRChat のプロフィール情報を取得できませんでした。ユーザー ID を確認するか、しばらくしてからもう一度お試しください。",
        "code_missing": "❌ VRChat の自己紹介に認証コードが**見つかりませんでした**。正しく入力されているか確認してください。",
        "not_age_verified": "❌ あなたの VRChat アカウントは**年齢確認済みではありません**。VRChat 公式の 18 歳以上の年齢確認が必要です。",
        "verified": "✅ **認証が完了しました！**\n**{guild}** で年齢確認が完了し、対象となるすべての O-SAVS サーバーに同期されました。\nVRChat のプロフィールから認証コードを削除して構いません。",
        "linked": "✅ **アカウントを連携しました！**\nVRChat の年齢確認がグローバルに記録されました。**{guild}** でロールが付与されなかった場合は、必要なロールの条件を満たしているか確認してください。",
        "required_role": "❌ このサーバーで年齢を認証するには、先に {role} ロールが必要です。",
        "maintenance": "⚠️ **メンテナンス中**\nO-SAVS は現在メンテナンス中のため、年齢確認は一時的にご利用いただけません。\nしばらくしてからもう一度お試しください。最新情報はサポートサーバー {support} で発表されます。",
        "data_delete_prompt": "⚠️ **データを削除しますか？**\nこれにより、あなたの O-SAVS 認証記録が完全に削除され、共有している**すべてのサーバー**から認証済みロールが削除されます。再度認証するまで、それらのサーバー内の年齢制限チャンネルへのアクセス権が失われます。\n\nこの操作は元に戻せませんが、いつでも再認証を行うことができます。",
        "data_delete_servers": "**認証が解除されるサーバー ({count})：**",
        "data_delete_more": "+他 {count} 件",
        "data_delete_ban_note": "グローバルBANの記録は処罰の執行のために保持され、このコマンドの影響を受けません。プライバシーポリシーをご確認ください。",
        "data_delete_confirm_button": "データを削除する",
        "data_delete_cancel_button": "キャンセル",
        "data_delete_none": "ℹ️ **削除するデータがありません**\nO-SAVS にあなたのアカウントの認証記録はありません。",
        "data_delete_none_banned": "ℹ️ **削除するデータがありません**\nO-SAVS にあなたのアカウントの認証記録はありません。グローバルBANの記録は処罰の執行のために保持されるため、このコマンドで削除することはできません。プライバシーポリシーをご確認ください。",
        "data_delete_pending": "⚠️ **すでに待機中です**\nすでに削除確認のプロンプトが開いています。ボタンを使用するか、期限切れになるまでお待ちください。",
        "data_delete_cancelled": "✅ **キャンセルされました**\n何も削除されませんでした。",
        "data_delete_expired": "⚠️ **確認の有効期限が切れました**\n何も削除されませんでした。データを削除したい場合は、もう一度コマンドを実行してください。",
        "data_delete_working": "⏳ **データを削除中...**\n私と共有しているサーバーが多い場合、少し時間がかかることがあります。",
        "data_delete_done": "✅ **データが削除されました**\nO-SAVS 認証記録が削除され、**{removed}** 個のサーバーから認証済みロールが削除されました。\n「年齢を認証」ボタンからいつでも再認証を行うことができます。",
        "data_delete_done_partial": "⚠️ **データは削除されましたが、一部のロールが残っています**\nO-SAVS 認証記録が削除され、**{removed}** 個のサーバーから認証済みロールが削除されましたが、次のサーバーでは削除できませんでした：{servers}\nそのサーバーのスタッフに削除を依頼してください。「年齢を認証」ボタンからいつでも再認証を行うことができます。",
        "data_delete_failed": "❌ **エラーが発生しました**\nデータを削除できなかったため、何も変更されませんでした。もう一度お試しいただくか、サポートサーバー {support} までお問い合わせください。",
        "invalid_title": "入力が無効です！",
        "invalid_body": "有効な VRChat ユーザー ID を検出できませんでした。\n**プロフィールのリンク**（例：`https://vrchat.com/home/user/usr_...`）または**ユーザー ID**（`usr_...`）をそのまま貼り付けてください。\nエラーだと思われる場合は、サポートサーバー {support} でサポートを受けられます。\n\n入力内容：`{input}`",
    },
    "ko": {
        "banned_discord": "❌ 회원님의 Discord 계정은 O-SAVS 관리 팀에 의해 차단되었습니다.\n차단이 잘못 적용되었다고 생각하신다면 {support} 지원 서버에 참여하여 이의를 제기할 수 있습니다.",
        "banned_vrchat": "❌ 회원님의 VRChat 계정은 O-SAVS 관리 팀에 의해 차단되었습니다.\n차단이 잘못 적용되었다고 생각하신다면 {support} 지원 서버에 참여하여 이의를 제기할 수 있습니다.",
        "linked_discord": "❌ 회원님의 Discord 계정은 이미 VRChat ID(`{vrc_id}`)와 연결되어 있습니다.\n계정 연결을 해제해야 한다면 {support} 지원 서버에 참여해 주세요.",
        "linked_vrchat": "❌ VRChat 계정(`{vrc_id}`)은 이미 다른 Discord 사용자와 연결되어 있습니다.",
        "fetch_failed": "❌ VRChat 프로필 데이터를 가져오지 못했습니다. 사용자 ID를 확인하거나 나중에 다시 시도해 주세요.",
        "code_missing": "❌ VRChat 소개(bio)에서 인증 코드를 **찾을 수 없습니다**. 올바르게 입력했는지 확인해 주세요.",
        "not_age_verified": "❌ 회원님의 VRChat 계정은 **연령 인증이 완료되지 않았습니다**. VRChat 공식 18+ 인증이 필요합니다.",
        "verified": "✅ **인증이 완료되었습니다!**\n**{guild}**에서 연령 인증이 완료되었으며, 자격이 되는 모든 O-SAVS 서버에 동기화되었습니다.\n이제 VRChat 프로필에서 인증 코드를 삭제하셔도 됩니다.",
        "linked": "✅ **계정이 연결되었습니다!**\nVRChat 연령 인증이 전체 서버에 기록되었습니다. **{guild}**에서 역할을 받지 못했다면 필요한 역할 조건을 충족하는지 확인해 주세요.",
        "required_role": "❌ 이 서버에서 연령 인증을 하려면 먼저 {role} 역할이 있어야 합니다.",
        "maintenance": "⚠️ **점검 중**\nO-SAVS가 현재 점검 중이어서 연령 인증을 일시적으로 이용할 수 없습니다.\n나중에 다시 시도해 주세요. 소식은 {support} 지원 서버에 게시됩니다.",
        "data_delete_prompt": "⚠️ **데이터를 삭제하시겠습니까?**\n이 작업은 O-SAVS 인증 기록을 영구적으로 삭제하고, 함께 있는 **모든 서버**에서 인증 완료 역할을 제거합니다. 다시 인증할 때까지 해당 서버들의 연령 제한 채널에 대한 액세스 권한을 잃게 됩니다.\n\n이 작업은 취소할 수 없지만, 언제든지 다시 인증할 수 있습니다.",
        "data_delete_servers": "**인증이 해제될 서버 ({count}):**",
        "data_delete_more": "+{count}개 더",
        "data_delete_ban_note": "글로벌 차단 기록은 제재 집행을 위해 유지되며 이 명령어의 영향을 받지 않습니다. 개인정보 처리방침을 참조하세요.",
        "data_delete_confirm_button": "내 데이터 삭제",
        "data_delete_cancel_button": "취소",
        "data_delete_none": "ℹ️ **삭제할 내용이 없습니다**\n계정에 대한 O-SAVS 인증 기록이 없습니다.",
        "data_delete_none_banned": "ℹ️ **삭제할 내용이 없습니다**\n계정에 대한 O-SAVS 인증 기록이 없습니다. 글로벌 차단 기록은 제재 집행을 위해 유지되며 이 명령어로 삭제할 수 없습니다. 개인정보 처리방침을 참조하세요.",
        "data_delete_pending": "⚠️ **이미 대기 중입니다**\n이미 삭제 확인창이 열려 있습니다. 해당 버튼을 사용하거나 만료될 때까지 기다려 주세요.",
        "data_delete_cancelled": "✅ **취소됨**\n아무것도 삭제되지 않았습니다.",
        "data_delete_expired": "⚠️ **확인 기한 만료**\n아무것도 삭제되지 않았습니다. 여전히 데이터를 삭제하고 싶다면 명령어를 다시 실행해 주세요.",
        "data_delete_working": "⏳ **데이터 삭제 중...**\n저와 공유하는 서버가 많다면 시간이 조금 걸릴 수 있습니다.",
        "data_delete_done": "✅ **데이터 삭제 완료**\nO-SAVS 인증 기록이 삭제되었으며, **{removed}**개의 서버에서 인증 완료 역할이 제거되었습니다.\n'연령 인증' 버튼을 눌러 언제든지 다시 인증할 수 있습니다.",
        "data_delete_done_partial": "⚠️ **데이터가 삭제되었으나 일부 역할이 남아 있습니다**\nO-SAVS 인증 기록이 삭제되었고 **{removed}**개의 서버에서 인증 완료 역할이 제거되었으나, 다음 서버에서는 제거하지 못했습니다: {servers}\n해당 서버 스태프에게 제거를 요청하세요. '연령 인증' 버튼을 눌러 언제든지 다시 인증할 수 있습니다.",
        "data_delete_failed": "❌ **문제가 발생했습니다**\n데이터를 삭제할 수 없어 아무것도 변경되지 않았습니다. 다시 시도해 주시거나 {support} 지원 서버로 문의해 주세요.",
        "invalid_title": "잘못된 입력입니다!",
        "invalid_body": "유효한 VRChat 사용자 ID를 찾을 수 없습니다.\n**프로필 링크**(예: `https://vrchat.com/home/user/usr_...`) 또는 **사용자 ID**(`usr_...`)를 그대로 붙여 넣어 주세요.\n오류라고 생각되시면 {support} 지원 서버에서 도움을 받을 수 있습니다.\n\n입력한 내용: `{input}`",
    },
    "fr": {
        "banned_discord": "❌ Votre compte Discord a été banni par l'équipe d'administration d'O-SAVS.\nSi vous pensez que ce bannissement est une erreur, vous pouvez faire appel en rejoignant le serveur de support {support}.",
        "banned_vrchat": "❌ Votre compte VRChat a été banni par l'équipe d'administration d'O-SAVS.\nSi vous pensez que ce bannissement est une erreur, vous pouvez faire appel en rejoignant le serveur de support {support}.",
        "linked_discord": "❌ Votre compte Discord est déjà lié à l'identifiant VRChat (`{vrc_id}`).\nSi vous devez dissocier ce compte, vous pouvez rejoindre le serveur de support {support}.",
        "linked_vrchat": "❌ Le compte VRChat (`{vrc_id}`) est déjà lié à un autre utilisateur Discord.",
        "fetch_failed": "❌ Impossible de récupérer les données du profil VRChat. Veuillez vérifier votre ID utilisateur ou réessayer plus tard.",
        "code_missing": "❌ Le code de vérification est **introuvable** dans votre bio VRChat. Assurez-vous de l'avoir saisi correctement.",
        "not_age_verified": "❌ Votre compte VRChat **n'est pas vérifié par âge**. La vérification officielle VRChat 18+ est requise.",
        "verified": "✅ **Vérification terminée !**\nVotre âge a été vérifié sur **{guild}** et synchronisé sur tous les serveurs O-SAVS éligibles.\nVous pouvez maintenant supprimer le code de vérification de votre profil VRChat.",
        "linked": "✅ **Compte lié !**\nVotre vérification d'âge VRChat a été enregistrée globalement. Si vous n'avez pas reçu le rôle sur **{guild}**, assurez-vous de remplir les conditions préalables requises.",
        "required_role": "❌ Vous devez posséder le rôle {role} avant de pouvoir vérifier votre âge sur ce serveur.",
        "maintenance": "⚠️ **En maintenance**\nO-SAVS est actuellement en maintenance, la vérification de l'âge est donc temporairement indisponible.\nVeuillez réessayer plus tard. Les mises à jour sont publiées sur le serveur de support {support}.",
        "data_delete_prompt": "⚠️ **Supprimer vos données ?**\nCela supprimera définitivement votre enregistrement de vérification O-SAVS et retirera votre rôle vérifié de **tous les serveurs que nous partageons**. Vous perdrez l'accès aux salons réservés aux adultes sur ces serveurs jusqu'à ce que vous vous revérifiiez.\n\nCette action est irréversible, mais vous pouvez vous revérifier à tout moment.",
        "data_delete_servers": "**Serveurs où vous ne serez plus vérifié ({count}) :**",
        "data_delete_more": "+{count} de plus",
        "data_delete_ban_note": "Les enregistrements de bannissements globaux sont conservés pour les faire respecter et ne sont pas affectés par cette commande. Consultez la politique de confidentialité.",
        "data_delete_confirm_button": "Supprimer mes données",
        "data_delete_cancel_button": "Annuler",
        "data_delete_none": "ℹ️ **Rien à supprimer**\nO-SAVS n'a aucun enregistrement de vérification pour votre compte.",
        "data_delete_none_banned": "ℹ️ **Rien à supprimer**\nO-SAVS n'a aucun enregistrement de vérification pour votre compte. Les enregistrements de bannissements globaux sont conservés pour les faire respecter et ne peuvent pas être supprimés avec cette commande. Consultez la politique de confidentialité.",
        "data_delete_pending": "⚠️ **Déjà en attente**\nVous avez déjà une confirmation de suppression ouverte. Utilisez ses boutons ou attendez qu'elle expire.",
        "data_delete_cancelled": "✅ **Annulé**\nRien n'a été supprimé.",
        "data_delete_expired": "⚠️ **Confirmation expirée**\nRien n'a été supprimé. Exécutez à nouveau la commande si vous souhaitez toujours supprimer vos données.",
        "data_delete_working": "⏳ **Suppression de vos données...**\nCela peut prendre un moment si vous partagez de nombreux serveurs avec moi.",
        "data_delete_done": "✅ **Données supprimées**\nVotre enregistrement de vérification O-SAVS a été supprimé et votre rôle vérifié a été retiré dans **{removed}** serveur(s).\nVous pouvez vous revérifier à tout moment avec le bouton Vérifier l'âge.",
        "data_delete_done_partial": "⚠️ **Données supprimées, certains rôles persistent**\nVotre enregistrement de vérification O-SAVS a été supprimé et votre rôle vérifié a été retiré dans **{removed}** serveur(s). Je n'ai pas pu le retirer dans : {servers}\nDemandez au staff de ce serveur de le retirer. Vous pouvez vous revérifier à tout moment avec le bouton Vérifier l'âge.",
        "data_delete_failed": "❌ **Un problème est survenu**\nVos données n'ont pas pu être supprimées et rien n'a été modifié. Veuillez réessayer ou nous contacter sur le serveur de support {support}.",
        "invalid_title": "Entrée invalide !",
        "invalid_body": "Impossible de détecter un ID utilisateur VRChat valide.\nVeuillez coller le **lien de votre profil** (ex. `https://vrchat.com/home/user/usr_...`) ou votre **ID utilisateur** brut (`usr_...`).\nSi vous pensez qu'il s'agit d'une erreur, vous pouvez obtenir de l'aide sur le serveur de support {support}.\n\nVous avez entré : `{input}`",
    },
    "ar": {
        "banned_discord": "❌ تم حظر حساب Discord الخاص بك من قبل فريق إدارة O-SAVS.\nإذا كنت تعتقد أن هذا الحظر تم عن طريق الخطأ، يمكنك تقديم استئناف من خلال الانضمام إلى خادم الدعم {support}.",
        "banned_vrchat": "❌ تم حظر حساب VRChat الخاص بك من قبل فريق إدارة O-SAVS.\nإذا كنت تعتقد أن هذا الحظر تم عن طريق الخطأ، يمكنك تقديم استئناف من خلال الانضمام إلى خادم الدعم {support}.",
        "linked_discord": "❌ حساب Discord الخاص بك مرتبط بالفعل بمعرف VRChat (`{vrc_id}`).\nإذا كنت بحاجة إلى إلغاء ربط هذا الحساب، يمكنك الانضمام إلى خادم الدعم {support}.",
        "linked_vrchat": "❌ حساب VRChat (`{vrc_id}`) مرتبط بالفعل بمستخدم Discord آخر.",
        "fetch_failed": "❌فشل في جلب بيانات ملف تعريف VRChat. يرجى التحقق من معرف المستخدم الخاص بك أو المحاولة مرة أخرى لاحقًا.",
        "code_missing": "❌ رمز التحقق **لم يتم العثور عليه** في السيرة الذاتية لـ VRChat. تأكد من إدخاله بشكل صحيح.",
        "not_age_verified": "❌ حساب VRChat الخاص بك **غير مؤكد العمر**. مطلوب التحقق الرسمي لـ VRChat 18+.",
        "verified": "✅ **اكتمل التحقق!**\nتم التحقق من عمرك في **{guild}** ومزامنته عبر جميع خوادم O-SAVS المؤهلة.\nيمكنك الآن إزالة رمز التحقق من ملف تعريف VRChat الخاص بك.",
        "linked": "✅ **تم ربط الحساب!**\nتم تسجيل التحقق من عمرك في VRChat عالمياً. إذا لم تتلق الدور في **{guild}**, تأكد من استيفاء أي متطلبات دور مطلوبة.",
        "required_role": "❌ يجب أن تمتلك دور {role} قبل أن تتمكن من التحقق من عمرك في هذا الخادم.",
        "maintenance": "⚠️ **تحت الصيانة**\nخاضع نظام O-SAVS للصيانة حالياً، لذا فإن التحقق من العمر غير متوفر مؤقتًا.\nيرجى المحاولة مرة أخرى لاحقًا. يتم نشر التحديثات في خادم الدعم {support}.",
        "data_delete_prompt": "⚠️ **حذف بياناتك؟**\nسيؤدي هذا إلى حذف سجل التحقق الخاص بك في O-SAVS بشكل دائم وإزالة دورك المتحقق منه من **كل خادم نشاركه**. ستفقد الوصول إلى القنوات المقيدة بالعمر في تلك الخوادم حتى تقوم بالتحقق مرة أخرى.\n\nلا يمكن التراجع عن هذا الإجراء، ولكن يمكنك التحقق مرة أخرى في أي وقت.",
        "data_delete_servers": "**الخوادم التي سيتم إلغاء تحققك فيها ({count}):**",
        "data_delete_more": "+{count} أخرى",
        "data_delete_ban_note": "يتم الاحتفاظ بسجلات الحظر الشامل لتطبيقها ولا تتأثر بهذا الأمر. راجع سياسة الخصوصية.",
        "data_delete_confirm_button": "حذف بياناتي",
        "data_delete_cancel_button": "إلغاء",
        "data_delete_none": "ℹ️ **لا يوجد شيء للحذف**\nليس لدى O-SAVS أي سجل تحقق لحسابك.",
        "data_delete_none_banned": "ℹ️ **لا يوجد شيء للحذف**\nليس لدى O-SAVS أي سجل تحقق لحسابك. يتم الاحتفاظ بسجلات الحظر الشامل لتطبيقها ولا يمكن حذفها بهذا الأمر. راجع سياسة الخصوصية.",
        "data_delete_pending": "⚠️ **قيد الانتظار بالفعل**\nلديك بالفعل تأكيد حذف مفتوح. استخدم أزراره أو انتظر حتى ينتهي.",
        "data_delete_cancelled": "✅ **تم الإلغاء**\nلم يتم حذف أي شيء.",
        "data_delete_expired": "⚠️ **انتهت صلاحية التأكيد**\nلم يتم حذف أي شيء. قم بتشغيل الأمر مرة أخرى إذا كنت لا تزال ترغب في حذف بياناتك.",
        "data_delete_working": "⏳ **جاري حذف بياناتك...**\nقد يستغرق هذا بعض الوقت إذا كنت تشارك العديد من الخوادم معي.",
        "data_delete_done": "✅ **تم حذف البيانات**\nتم حذف سجل التحقق الخاص بك في O-SAVS، وتمت إزالة دورك المتحقق منه في **{removed}** خادم (خوادم).\nيمكنك التحقق مرة أخرى في أي وقت باستخدام زر التحقق من العمر.",
        "data_delete_done_partial": "⚠️ **تم حذف البيانات، وبقيت بعض الأدوار**\nتم حذف سجل التحقق الخاص بك في O-SAVS، وتمت إزالة دورك المتحقق منه في **{removed}** خادم (خوادم). لم أتمكن من إزالته في: {servers}\nاطلب من طاقم عمل هذا الخادم إزالته. يمكنك التحقق مرة أخرى في أي وقت باستخدام زر التحقق من العمر.",
        "data_delete_failed": "❌ **حدث خطأ ما**\nتعذر حذف بياناتك ولم يتم تغيير أي شيء. يرجى المحاولة مرة أخرى أو الاتصال بنا في خادم الدعم {support}.",
        "invalid_title": "إدخال غير صالح!",
        "invalid_body": "تعذر اكتشاف معرف مستخدم VRChat صالح.\nيرجى لصق **رابط ملفك الشخصي** (مثل `https://vrchat.com/home/user/usr_...`) أو **معرف المستخدم** (`usr_...`).\nإذا كنت تعتقد أن هذا خطأ، يمكنك الحصول على المساعدة في خادم الدعم {support}.\n\nأدخلت: `{input}`",
    },
    "id": {
        "banned_discord": "❌ Akun Discord Anda telah diblokir oleh tim administrasi O-SAVS.\nJika Anda yakin pemblokiran ini adalah sebuah kesalahan, Anda dapat mengajukan banding dengan bergabung ke server dukungan {support}.",
        "banned_vrchat": "❌ Akun VRChat Anda telah diblokir oleh tim administrasi O-SAVS.\nJika Anda yakin pemblokiran ini adalah sebuah kesalahan, Anda dapat mengajukan banding dengan bergabung ke server dukungan {support}.",
        "linked_discord": "❌ Akun Discord Anda sudah ditautkan ke ID VRChat (`{vrc_id}`).\nJika Anda perlu membatalkan tautan akun ini, Anda dapat bergabung ke server dukungan {support}.",
        "linked_vrchat": "❌ Akun VRChat (`{vrc_id}`) sudah ditautkan ke pengguna Discord lain.",
        "fetch_failed": "❌ Gagal mengambil data profil VRChat. Harap verifikasi ID Pengguna Anda atau coba lagi nanti.",
        "code_missing": "❌ Kode verifikasi **tidak ditemukan** di bio VRChat Anda. Pastikan Anda memasukkannya dengan benar.",
        "not_age_verified": "❌ Akun VRChat Anda **belum terverifikasi usianya**. Verifikasi resmi VRChat 18+ diperlukan.",
        "verified": "✅ **Verifikasi selesai!**\nUsia Anda telah diverifikasi di **{guild}** dan disinkronkan di semua server O-SAVS yang memenuhi syarat.\nSekarang Anda dapat menghapus kode verifikasi dari profil VRChat Anda.",
        "linked": "✅ **Akun Ditautkan!**\nVerifikasi usia VRChat Anda telah dicatat secara global. Jika Anda tidak menerima peran di **{guild}**, pastikan Anda memenuhi prasyarat peran yang diperlukan.",
        "required_role": "❌ Anda harus memiliki peran {role} sebelum dapat memverifikasi usia di server ini.",
        "maintenance": "⚠️ **Dalam Pemeliharaan**\nO-SAVS sedang dalam pemeliharaan, sehingga verifikasi usia untuk sementara tidak tersedia.\nSilakan coba lagi nanti. Pembaruan diposting di server dukungan {support}.",
        "data_delete_prompt": "⚠️ **Hapus Data Anda?**\nIni akan menghapus catatan verifikasi O-SAVS Anda secara permanen dan menghapus peran terverifikasi Anda dari **setiap server yang kita bagikan**. Anda akan kehilangan akses ke kanal yang dibatasi usia di server tersebut hingga Anda memverifikasi ulang.\n\nTindakan ini tidak dapat dibatalkan, tetapi Anda dapat memverifikasi ulang kapan saja.",
        "data_delete_servers": "**Server tempat verifikasi Anda akan dicabut ({count}):**",
        "data_delete_more": "+{count} lagi",
        "data_delete_ban_note": "Catatan larangan global disimpan untuk penegakannya dan tidak terpengaruh oleh perintah ini. Lihat Kebijakan Privasi.",
        "data_delete_confirm_button": "Hapus data saya",
        "data_delete_cancel_button": "Batal",
        "data_delete_none": "ℹ️ **Tidak Ada yang Dihapus**\nO-SAVS tidak memiliki catatan verifikasi untuk akun Anda.",
        "data_delete_none_banned": "ℹ️ **Tidak Ada yang Dihapus**\nO-SAVS tidak memiliki catatan verifikasi untuk akun Anda. Catatan larangan global disimpan untuk penegakannya dan tidak dapat dihapus dengan perintah ini. Lihat Kebijakan Privasi.",
        "data_delete_pending": "⚠️ **Sudah Menunggu**\nAnda sudah memiliki konfirmasi penghapusan yang terbuka. Gunakan tombolnya atau tunggu hingga kedaluwarsa.",
        "data_delete_cancelled": "✅ **Dibatalkan**\nTidak ada yang dihapus.",
        "data_delete_expired": "⚠️ **Konfirmasi Kedaluwarsa**\nTidak ada yang dihapus. Jalankan perintah lagi jika Anda masih ingin menghapus data Anda.",
        "data_delete_working": "⏳ **Menghapus Data Anda...**\nIni mungkin memerlukan sedikit waktu jika Anda berbagi banyak server dengan saya.",
        "data_delete_done": "✅ **Data Dihapus**\nCatatan verifikasi O-SAVS Anda telah dihapus, dan peran terverifikasi Anda telah dihapus di **{removed}** server.\nAnda dapat memverifikasi ulang kapan saja dengan tombol Verifikasi Usia.",
        "data_delete_done_partial": "⚠️ **Data Dihapus, Beberapa Peran Tersisa**\nCatatan verifikasi O-SAVS Anda telah dihapus, dan peran terverifikasi Anda telah dihapus di **{removed}** server. Saya tidak dapat menghapusnya di: {servers}\nMinta staf server tersebut untuk menghapusnya. Anda dapat memverifikasi ulang kapan saja dengan tombol Verifikasi Usia.",
        "data_delete_failed": "❌ **Terjadi Kesalahan**\nData Anda tidak dapat dihapus, dan tidak ada yang diubah. Silakan coba lagi, atau hubungi kami di server dukungan {support}.",
        "invalid_title": "Masukan Tidak Valid!",
        "invalid_body": "Tidak dapat mendeteksi ID Pengguna VRChat yang valid.\nHarap tempel **tautan profil** Anda (mis. `https://vrchat.com/home/user/usr_...`) atau **ID Pengguna** mentah (`usr_...`).\nJika Anda yakin ini adalah kesalahan, Anda bisa mendapatkan bantuan di server dukungan {support}.\n\nAnda memasukkan: `{input}`",
    },
    "pt-PT": {
        "banned_discord": "❌ A sua conta do Discord foi banida pela equipa de administração do O-SAVS.\nSe acredita que este banimento foi emitido por engano, pode recorrer juntando-se ao servidor de suporte {support}.",
        "banned_vrchat": "❌ A sua conta do VRChat foi banida pela equipa de administração do O-SAVS.\nSe acredita que este banimento foi emitido por engano, pode recorrer juntando-se ao servidor de suporte {support}.",
        "linked_discord": "❌ A sua conta do Discord já está associada ao ID do VRChat (`{vrc_id}`).\nSe precisar de desassociar esta conta, pode juntar-se ao servidor de suporte {support}.",
        "linked_vrchat": "❌ A conta do VRChat (`{vrc_id}`) já está associada a outro utilizador do Discord.",
        "fetch_failed": "❌ Falha ao obter os dados do perfil do VRChat. Por favor, verifique o seu ID de utilizador ou tente novamente mais tarde.",
        "code_missing": "❌ O código de verificação **não foi encontrado** na sua bio do VRChat. Certifique-se de que o introduziu corretamente.",
        "not_age_verified": "❌ A sua conta do VRChat **não tem a idade verificada**. A verificação oficial de 18+ do VRChat é obrigatória.",
        "verified": "✅ **Verificação concluída!**\nA sua idade foi verificada em **{guild}** e sincronizada em todos os servidores O-SAVS elegíveis.\nAgora pode remover o código de verificação do seu perfil do VRChat.",
        "linked": "✅ **Conta associada!**\nA sua verificação de idade do VRChat foi registada globalmente. Se não recebeu o cargo em **{guild}**, certifique-se de que cumpre todos os pré-requisitos necessários.",
        "required_role": "❌ Deve ter o cargo {role} antes de poder verificar a sua idade neste servidor.",
        "maintenance": "⚠️ **Em manutenção**\nO O-SAVS está atualmente em manutenção, pelo que a verificação de idade está temporariamente indisponível.\nPor favor, tente novamente mais tarde. As atualizações são publicadas no servidor de suporte {support}.",
        "data_delete_prompt": "⚠️ **Eliminar os seus dados?**\nIsto irá eliminar permanentemente o seu registo de verificação do O-SAVS e remover o seu cargo verificado de **todos os servidores que partilhamos**. Perderá o acesso a canais com restrição de idade nesses servidores até se verificar novamente.\n\nIsto não pode ser desfeito, mas pode verificar-se novamente a qualquer momento.",
        "data_delete_servers": "**Servidores onde a verificação será removida ({count}):**",
        "data_delete_more": "+{count} mais",
        "data_delete_ban_note": "Os registos de bans globais são mantidos para os fazer cumprir e não são afetados por este comando. Consulte a Política de Privacidade.",
        "data_delete_confirm_button": "Eliminar os meus dados",
        "data_delete_cancel_button": "Cancelar",
        "data_delete_none": "ℹ️ **Nada para eliminar**\nO O-SAVS não tem nenhum registo de verificação para a sua conta.",
        "data_delete_none_banned": "ℹ️ **Nada para eliminar**\nO O-SAVS não tem nenhum registo de verificação para a sua conta. Os registos de bans globais são mantidos para os fazer cumprir e não podem ser eliminados com este comando. Consulte a Política de Privacidade.",
        "data_delete_pending": "⚠️ **Já a aguardar**\nJá tem uma confirmação de eliminação aberta. Utilize os botões da mesma ou espere que expire.",
        "data_delete_cancelled": "✅ **Cancelado**\nNada foi eliminado.",
        "data_delete_expired": "⚠️ **Confirmação expirada**\nNada foi eliminado. Execute o comando novamente se ainda quiser eliminar os seus dados.",
        "data_delete_working": "⏳ **A eliminar os seus dados...**\nIsto pode demorar um pouco se partilhar muitos servidores comigo.",
        "data_delete_done": "✅ **Dados eliminados**\nO seu registo de verificação do O-SAVS foi eliminado e o seu cargo verificado foi removido em **{removed}** servidor(es).\nPode verificar-se novamente a qualquer momento com o botão Verificar idade.",
        "data_delete_done_partial": "⚠️ **Dados eliminados, alguns cargos permanecem**\nO seu registo de verificação do O-SAVS foi eliminado e o seu cargo verificado foi removido em **{removed}** servidor(es). Não foi possível removê-lo em: {servers}\nPeça à equipa desse servidor para o remover. Pode verificar-se novamente a qualquer momento com o botão Verificar idade.",
        "data_delete_failed": "❌ **Algo correu mal**\nOs seus dados não puderam ser eliminados e nada foi alterado. Por favor, tente novamente ou contacte-nos no servidor de suporte {support}.",
        "invalid_title": "Entrada inválida!",
        "invalid_body": "Não foi possível detetar un ID de utilizador do VRChat válido.\nPor favor, cole a **ligação do seu perfil** (ex. `https://vrchat.com/home/user/usr_...`) ou o **ID de utilizador** (`usr_...`).\nSe acredita que isto é um erro, pode obter assistência no servidor de suporte {support}.\n\nIntroduziu: `{input}`",
    },
    "fil": {
        "banned_discord": "❌ Ang iyong Discord account ay binura/bina-ban ng administration team para sa O-SAVS.\nKung naniniwala kang ang ban na ito ay nagmula sa pagkakamali, maaari kang mag-apela sa pamamagitan ng pag-join sa {support} support server.",
        "banned_vrchat": "❌ Ang iyong VRChat account ay binura/bina-ban ng administration team para sa O-SAVS.\nKung naniniwala kang ang ban na ito ay nagmula sa pagkakamali, maaari kang mag-apela sa pamamagitan ng pag-join sa {support} support server.",
        "linked_discord": "❌ Ang iyong Discord account ay naka-link na sa VRChat ID (`{vrc_id}`).\nKung kailangan mong i-unlink ang account na ito, maaari kang sumali sa {support} support server.",
        "linked_vrchat": "❌ Ang VRChat account (`{vrc_id}`) ay naka-link na sa ibang Discord user.",
        "fetch_failed": "❌ Nabigong makuha ang data ng VRChat profile. Mangyaring suriin ang iyong User ID o subukang muli mamaya.",
        "code_missing": "❌ Ang verification code ay **hindi nahanap** sa iyong VRChat bio. Siguraduhing nailagay mo ito nang tama.",
        "not_age_verified": "❌ Ang iyong VRChat account ay **hindi age verified**. Kinakailangan ang opisyal na VRChat 18+ verification.",
        "verified": "✅ **Kumpleto na ang verification!**\nNa-verify ang iyong edad sa **{guild}** at na-sync sa lahat ng kwalipikadong O-SAVS servers.\nMaaari mo nang alisin ang verification code sa iyong VRChat profile.",
        "linked": "✅ **Naka-link na ang Account!**\nAng iyong VRChat age verification ay naitala globally. Kung hindi mo natanggap ang role sa **{guild}**, tiyaking natutugunan mo ang anumang kinakailangang role prerequisites.",
        "required_role": "❌ Kailangan mong magkaroon ng {role} role bago mo ma-verify ang iyong edad sa server na ito.",
        "maintenance": "⚠️ **Kasalukuyang Maintenance**\nKasalukuyang sumasailalim sa maintenance ang O-SAVS, kaya pansamantalang hindi available ang age verification.\nSubukang muli mamaya. Ang mga update ay naka-post sa {support} support server.",
        "data_delete_prompt": "⚠️ **I-delete ang iyong Data?**\nAalisin nito nang permanente ang iyong O-SAVS verification record at aalisin ang iyong verified role mula sa **bawat server na pinagsasaluhan natin**. Mawawalan ka ng access sa mga age-gated channel sa mga server na iyon hanggang sa mag-verify kang muli.\n\nHindi na ito maibabalik, ngunit maaari kang mag-verify muli anumang oras.",
        "data_delete_servers": "**Mga server kung saan aalisin ang iyong verification ({count}):**",
        "data_delete_more": "+{count} pa",
        "data_delete_ban_note": "Ang mga record ng global bans ay pinapanatili upang maipatupad ang mga ito at hindi naaapektuhan ng command na ito. Tingnan ang Privacy Policy.",
        "data_delete_confirm_button": "I-delete ang aking data",
        "data_delete_cancel_button": "Kanselahin",
        "data_delete_none": "ℹ️ **Walang Made-delete**\nWalang verification record ang O-SAVS para sa iyong account.",
        "data_delete_none_banned": "ℹ️ **Walang Made-delete**\nWalang verification record ang O-SAVS para sa iyong account. Ang mga record ng global bans ay pinapanatili upang maipatupad ang mga ito at hindi maaaring i-delete gamit ang command na ito. Tingnan ang Privacy Policy.",
        "data_delete_pending": "⚠️ **Naghihintay na**\nMayroon ka nang bukas na deletion confirmation. Gamitin ang mga button nito o hintayin itong mag-expire.",
        "data_delete_cancelled": "✅ **Kina-cancel**\nWalang dinelete.",
        "data_delete_expired": "⚠️ **Nag-expire na ang Confirmation**\nWalang dinelete. Patakbuhin muli ang command kung gusto mo pa ring i-delete ang iyong data.",
        "data_delete_working": "⏳ **Binubura ang iyong Data...**\nMaaaring tumagal ito nang kaunti kung marami kang server na kasama ako.",
        "data_delete_done": "✅ **Na-delete na ang Data**\nAng iyong O-SAVS verification record ay nabura na, at ang iyong verified role ay tinanggal sa **{removed}** server.\nMaaari kang mag-verify muli anumang oras gamit ang Veripikahin ang Edad button.",
        "data_delete_done_partial": "⚠️ **Na-delete ang Data, May Ilang Rolong Natira**\nAng iyong O-SAVS verification record ay nabura na, at ang iyong verified role ay tinanggal sa **{removed}** server. Hindi ko ito matanggal sa: {servers}\nHilingin sa staff ng server na iyon na alisin ito. Maaari kang mag-verify muli anumang oras gamit ang Veripikahin ang Edad button.",
        "data_delete_failed": "❌ **May Mali Na Nangyari**\nHindi na-delete ang iyong data, at walang binago. Subukang muli, o makipag-ugnayan sa amin sa {support} support server.",
        "invalid_title": "Invalid na Input!",
        "invalid_body": "Hindi matukoy ang wastong VRChat User ID.\nMangyaring i-paste ang iyong **profile link** (hal. `https://vrchat.com/home/user/usr_...`) o raw **User ID** (`usr_...`).\nKung naniniwala kang error ito, maaari kang humingi ng tulong sa {support} support server.\n\nAng inilagay mo: `{input}`",
    },
    "he": {
        "banned_discord": "❌ חשבון ה-Discord שלך הוחרם על ידי צוות הניהול של O-SAVS.\nאם אתה מאמין שחסימה זו ניתנה בטעות, באפשרותך לערער על ידי הצטרפות לשרת התמיכה {support}.",
        "banned_vrchat": "❌ חשבון ה-VRChat שלך הוחרם על ידי צוות הניהול של O-SAVS.\nאם אתה מאמין שחסימה זו ניתנה בטעות, באפשרותך לערער על ידי הצטרפות לשרת התמיכה {support}.",
        "linked_discord": "❌ חשבון ה-Discord שלך כבר מקושר למזהה VRChat (`{vrc_id}`).\nאם עליך לבטל את קישור החשבון, באפשרותך להצטרף לשרת התמיכה {support}.",
        "linked_vrchat": "❌ חשבון ה-VRChat (`{vrc_id}`) כבר מקושר למשתמש Discord אחר.",
        "fetch_failed": "❌ נכשל בהבאת נתוני פרופיל VRChat. אנא בדק את מזהה המשתנס שלך או נסה שוב מאוחר יותר.",
        "code_missing": "❌ קוד האימות **לא נמצא** בביו של ה-VRChat שלך. ודא שהזנת אותו נכון.",
        "not_age_verified": "❌ חשבון ה-VRChat שלך **אינו מאומת גיל**. נדרש אימות רשמי של VRChat 18+.",
        "verified": "✅ **האימות הושלם!**\nגילך אומת ב-**{guild}** וסונכרן בכל שרתי O-SAVS הזכאים.\nכעת תוכל להסיר את קוד האימות מפרופיל ה-VRChat שלך.",
        "linked": "✅ **החשבון קושר!**\nאימות הגיל שלך ב-VRChat נרשם גלובלית. אם לא קיבלת את התפקיד ב-**{guild}**, ודא שאתה עומד בדרישות התפקיד הנדרשות.",
        "required_role": "❌ עליך להחזיק בתפקיד {role} לפני שתוכל לאמת את גילך בשרת זה.",
        "maintenance": "⚠️ **תחת תחזוקה**\nO-SAVS נמצא כעת בתחזוקה, ולכן אימות הגיל אינו זמין באופן זמני.\nנסה שוב מאוחר יותר. עדכונים מפורסמים בשרת התמיכה {support}.",
        "data_delete_prompt": "⚠️ **למחוק את הנתונים שלך?**\nפעולה זו תמחק לצמיתות את רשומת האימות שלך ב-O-SAVS ותסיר את התפקיד המאומת שלך מ**כל שרת משותף**. תאבד את הגישה לערוצים המוגבלים לפי גיל בשרתים אלו עד שתאמת מחדש.\n\nלא ניתן לבטל פעולה זו, אך באפשרותך לאמת מחדש בכל עת.",
        "data_delete_servers": "**שרתים שבהם האימות שלך יוסרת ({count}):**",
        "data_delete_more": "+{count} נוספים",
        "data_delete_ban_note": "רישומי חסימות גלובליות נשמרים לצורך אכיفتם ואינם מושפעים מפקודה זו. ראה את מדיניות הפרטיות.",
        "data_delete_confirm_button": "מחק את הנתונים שלי",
        "data_delete_cancel_button": "ביטול",
        "data_delete_none": "ℹ️ **אין מה למחוק**\nל-O-SAVS אין רשומת אימות עבור החשבון שלך.",
        "data_delete_none_banned": "ℹ️ **אין מה למחוק**\nל-O-SAVS אין רשומת אימות עבור החשבון שלך. רישומי חסימות גלובליות נשמרים לצורך אכיפתם ולא ניתן למחוק אותם באמצעות פקודה זו. ראה את מדיניות הפרטיות.",
        "data_delete_pending": "⚠️ **כבר ממתין**\nכבר יש לך אישור מחיקה פתוח. השתמש בכפתורים שלו או המתן עד שפג תוקפו.",
        "data_delete_cancelled": "✅ **בוטל**\nדבר לא נמחק.",
        "data_delete_expired": "⚠️ **פג תוקף האישור**\nדבר לא נמחק. הפעל את הפקודה שוב אם עדיין ברצונך למחוק את הנתונים שלך.",
        "data_delete_working": "⏳ **מוחק את הנתונים שלך...**\nפעולה זו עשויה לקחת זמן קצר אם יש לך שרתים רבים משותפים איתי.",
        "data_delete_done": "✅ **הנתונים נמחקו**\nרשומת האימות שלך ב-O-SAVS נמחקה, והתפקיד המאומת שלך הוסר ב-**{removed}** שרת(ים).\nבאפשרותך לאמת מחדש בכל עת באמצעות כפתור אימות גיל.",
        "data_delete_done_partial": "⚠️ **הנתונים נמחקו, חלק מהתפקידים נשארו**\nרשומת האימות שלך ב-O-SAVS נמחקה, והתפקיד המאומת שלך הוסר ב-**{removed}** שרת(ים). לא הצלחתי להסיר אותו ב: {servers}\nבקש מצוות השרת הזה להסיר אותו. באפשרותך לאמת מחדש בכל עת באמצעות כפתור אימות גיל.",
        "data_delete_failed": "❌ **משהו השתבש**\nלא ניתן היה למחוק את הנתונים שלך, ודבר לא שונה. אנא נסה שוב או צור איתנו קשר בשרת התמיכה {support}.",
        "invalid_title": "קלט לא חוקי!",
        "invalid_body": "לא ניתן לזהות מזהה משתמש VRChat חוקי.\nאנא הדבק את **קישור הפרופיל** שלך (למשל `https://vrchat.com/home/user/usr_...`) או את **מזהה המשתמש** הישיר (`usr_...`).\nאם אתה מאמין שזו טעות, באפשרותך לקבל עזרה בשרת התמיכה {support}.\n\nהזנת: `{input}`",
    },
    "fi": {
        "banned_discord": "❌ O-SAVS:n ylläpito on bannannut Discord-tilisi.\nJos uskot, että tämä banne annettiin virheellisesti, voit valittaa liittymällä tukipalvelimelle {support}.",
        "banned_vrchat": "❌ O-SAVS:n ylläpito on bannannut VRChat-tilisi.\nJos uskot, että tämä banne annettiin virheellisesti, voit valittaa liittymällä tukipalvelimelle {support}.",
        "linked_discord": "❌ Discord-tilisi on jo linkitetty VRChat-ID:hen (`{vrc_id}`).\nJos sinun täytyy poistaa linkitys, voit liittyä tukipalvelimelle {support}.",
        "linked_vrchat": "❌ VRChat-tili (`{vrc_id}`) on jo linkitetty toiseen Discord-käyttäjään.",
        "fetch_failed": "❌ VRChat-profiilitietojen haku epäonnistui. Tarkista käyttäjätunnuksesi tai yritä myöhemmin uudelleen.",
        "code_missing": "❌ Vahvistuskoodia **ei löytynyt** VRChat-biografiastasi. Varmista, että kirjoitit sen oikein.",
        "not_age_verified": "❌ VRChat-tilisi **ei ole ikäverifioitu**. Virallinen VRChat 18+ -vahvistus vaaditaan.",
        "verified": "✅ **Vahvistus valmis!**\nIkäsi on vahvistettu palvelimella **{guild}** ja synkronoitu kaikkien kelvollisten O-SAVS-palvelimien kesken.\nVoit nyt poistaa vahvistuskoodin VRChat-profiilistasi.",
        "linked": "✅ **Tili linkitetty!**\nVRChat-ikäverifiointisi on tallennettu maailmanlaajuisesti. Jos et saanut roolia palvelimella **{guild}**, varmista, että täytät vaaditut rooliehdot.",
        "required_role": "❌ Sinulla täytyy olla rooli {role}, ennen kuin voit vahvistaa ikäsi tällä palvelimella.",
        "maintenance": "⚠️ **Huoltokatko**\nO-SAVS on tällä hetkellä huollossa, joten ikäverifiointi ei ole tilapäisesti saatavilla.\nYritä myöhemmin uudelleen. Päivitykset ilmoitetaan tukipalvelimella {support}.",
        "data_delete_prompt": "⚠️ **Poistetaanko tietosi?**\nTämä poistaa pysyvästi O-SAVS-vahvistustietueesi ja poistaa vahvistetun roolisi **jokaiselta yhteiseltä palvelimeltamme**. Menetät pääsyn ikärajattuihin kanaville kyseisillä palvelimilla, kunnes vahvistat uudelleen.\n\nTätä ei voi peruuttaa, mutta voit vahvistaa uudelleen milloin tahansa.",
        "data_delete_servers": "**Palvelimet, joilla vahvistuksesi poistetaan ({count}):**",
        "data_delete_more": "+{count} muuta",
        "data_delete_ban_note": "Globaalien bannien tietueet säilytetään niiden täytäntöönpanoa varten, eikä tämä komento vaikuta niihin. Katso tietosuojakäytäntö.",
        "data_delete_confirm_button": "Poista tietoni",
        "data_delete_cancel_button": "Peruuta",
        "data_delete_none": "ℹ️ **Ei poistettavaa**\nO-SAVS:llä ei ole vahvistustietuetta tilillesi.",
        "data_delete_none_banned": "ℹ️ **Ei poistettavaa**\nO-SAVS:llä ei ole vahvistustietuetta tilillesi. Globaalien bannien tietueet säilytetään niiden täytäntöönpanoa varten, eikä niitä voi poistaa tällä komennolla. Katso tietosuojakäytäntö.",
        "data_delete_pending": "⚠️ **Jo odottamassa**\nSinulla on jo avoin poiston vahvistus. Käytä sen painikkeita tai odota sen vanhenemista.",
        "data_delete_cancelled": "✅ **Peruutettu**\nMitään ei poistettu.",
        "data_delete_expired": "⚠️ **Vahvistus vanhentunut**\nMitään ei poistettu. Suorita komento uudelleen, jos haluat silti poistaa tietosi.",
        "data_delete_working": "⏳ **Poistetaan tietojasi...**\nTämä voi kestää hetken, jos jaat kanssani paljon palvelimia.",
        "data_delete_done": "✅ **Tiedot poistettu**\nO-SAVS-vahvistustietueesi on poistettu ja vahvistettu roolisi poistettiin **{removed}** palvelimelta.\nVoit vahvistaa uudelleen milloin tahansa Vahvista ikä -painikkeella.",
        "data_delete_done_partial": "⚠️ **Tiedot poistettu, joitakin rooleja jäi jäljelle**\nO-SAVS-vahvistustietueesi on poistettu ja vahvistettu roolisi poistettiin **{removed}** palvelimelta. En voinut poistaa sitä täällä: {servers}\nPyydä kyseisen palvelimen henkilökuntaa poistamaan se. Voit vahvistaa uudelleen milloin tahansa Vahvista ikä -painikkeella.",
        "data_delete_failed": "❌ **Jotain meni pieleen**\nTietojasi ei voitu poistaa, eikä mitään muutettu. Yritä uudelleen tai ota meihin yhteyttä tukipalvelimella {support}.",
        "invalid_title": "Virheellinen syöte!",
        "invalid_body": "Kelvollista VRChat-käyttäjätunnusta ei löytynyt.\nLiitä **profiililinkkisi** (esim. `https://vrchat.com/home/user/usr_...`) tai pelkkä **käyttäjätunnus** (`usr_...`).\nJos uskot tämän olevan virhe, voit pyytää apua tukipalvelimelta {support}.\n\nSyötit: `{input}`",
    },
    "ms": {
        "banned_discord": "❌ Akaun Discord anda telah disekat oleh pasukan pentadbiran untuk O-SAVS.\nJika anda percaya sekatan ini dilakukan secara tidak sengaja, anda boleh merayu dengan menyertai pelayan sokongan {support}.",
        "banned_vrchat": "❌ Akaun VRChat anda telah disekat oleh pasukan pentadbiran untuk O-SAVS.\nJika anda percaya sekatan ini dilakukan secara tidak sengaja, anda boleh merayu dengan menyertai pelayan sokongan {support}.",
        "linked_discord": "❌ Akaun Discord anda sudah dipautkan ke ID VRChat (`{vrc_id}`).\nJika anda perlu membatalkan pautan akaun ini, anda boleh menyertai pelayan sokongan {support}.",
        "linked_vrchat": "❌ Akaun VRChat (`{vrc_id}`) sudah dipautkan kepada pengguna Discord yang lain.",
        "fetch_failed": "❌ Gagal mendapatkan data profil VRChat. Sila sahkan ID Pengguna anda atau cuba lagi nanti.",
        "code_missing": "❌ Kod pengesahan **tidak dijumpai** dalam bio VRChat anda. Pastikan anda memasukkannya dengan betul.",
        "not_age_verified": "❌ Akaun VRChat anda **belum disahkan umur**. Pengesahan rasmi VRChat 18+ diperlukan.",
        "verified": "✅ **Pengesahan selesai!**\nUmur anda telah disahkan dalam **{guild}** dan disegerakkan merentas semua pelayan O-SAVS yang layak.\nAnda kini boleh membuang kod pengesahan daripada profil VRChat anda.",
        "linked": "✅ **Akaun Dipautkan!**\nPengesahan umur VRChat anda telah direkodkan secara global. Jika anda tidak menerima peranan dalam **{guild}**, pastikan anda memenuhi sebarang prasyarat peranan yang diperlukan.",
        "required_role": "❌ Anda mesti mempunyai peranan {role} sebelum anda boleh mengesahkan umur anda di pelayan ini.",
        "maintenance": "⚠️ **Dalam Penyelenggaraan**\nO-SAVS sedang dalam penyelenggaraan, jadi pengesahan umur tidak tersedia buat sementara waktu.\nSila cuba lagi nanti. Kemas kini disiarkan di pelayan sokongan {support}.",
        "data_delete_prompt": "⚠️ **Padam Data Anda?**\nIni akan memadamkan rekod pengesahan O-SAVS anda selama-lamanya dan mengalih keluar peranan disahkan anda daripada **setiap pelayan yang kita kongsi**. Anda akan kehilangan akses ke saluran terhad umur di pelayan tersebut sehingga anda mengesahkan semula.\n\nTindakan ini tidak boleh dibatalkan, tetapi anda boleh mengesahkan semula pada bila-bila masa.",
        "data_delete_servers": "**Pelayan yang anda akan dinyahahkan ({count}):**",
        "data_delete_more": "+{count} lagi",
        "data_delete_ban_note": "Rekod sekatan global disimpan untuk menguatkuasakannya dan tidak terjejas oleh arahan ini. Lihat Dasar Privasi.",
        "data_delete_confirm_button": "Padam data saya",
        "data_delete_cancel_button": "Batal",
        "data_delete_none": "ℹ️ **Tiada Apa untuk Dipadamkan**\nO-SAVS tiada rekod pengesahan untuk akaun anda.",
        "data_delete_none_banned": "ℹ️ **Tiada Apa untuk Dipadamkan**\nO-SAVS tiada rekod pengesahan untuk akaun anda. Rekod sekatan global disimpan untuk menguatkuasakannya dan tidak boleh dipadamkan dengan arahan ini. Lihat Dasar Privasi.",
        "data_delete_pending": "⚠️ **Sudah Menunggu**\nAnda sudah mempunyai pengesahan pemadaman yang terbuka. Gunakan butangnya, atau tunggu sehingga ia tamat tempoh.",
        "data_delete_cancelled": "✅ **Dibatalkan**\nTiada apa-apa yang dipadamkan.",
        "data_delete_expired": "⚠️ **Pengesahan Tamat Tempoh**\nTiada apa-apa yang dipadamkan. Jalankan arahan sekali lagi jika anda masih mahu memadamkan data anda.",
        "data_delete_working": "⏳ **Memadamkan Data Anda...**\nIni mungkin mengambil sedikit masa jika anda berkongsi banyak pelayan dengan saya.",
        "data_delete_done": "✅ **Data Dipadamkan**\nRekod pengesahan O-SAVS anda telah dipadamkan, dan peranan disahkan anda telah dialih keluar dalam **{removed}** pelayan.\nAnda boleh mengesahkan semula pada bila-bila masa dengan butang Sahkan Umur.",
        "data_delete_done_partial": "⚠️ **Data Dipadamkan, Sesetengah Peranan Kekal**\nRekod pengesahan O-SAVS anda telah dipadamkan, dan peranan disahkan anda telah dialih keluar dalam **{removed}** pelayan. Saya tidak dapat mengeluarkannya di: {servers}\nMinta staf pelayan tersebut untuk mengeluarkannya. Anda boleh mengesahkan semula pada bila-bila masa dengan butang Sahkan Umur.",
        "data_delete_failed": "❌ **Sesuatu Berjalan Salah**\nData anda tidak dapat dipadamkan, dan tiada apa-apa yang diubah. Sila cuba lagi, atau hubungi kami di pelayan sokongan {support}.",
        "invalid_title": "Input Tidak Sah!",
        "invalid_body": "Tidak dapat mengesan ID Pengguna VRChat yang sah.\nSila tampal **pautan profil** anda (cth. `https://vrchat.com/home/user/usr_...`) atau **ID Pengguna** asal (`usr_...`).\nJika anda percaya ini adalah ralat, anda boleh mendapatkan bantuan di pelayan sokongan {support}.\n\nAnda memasukkan: `{input}`",
    },
    "sk": {
        "banned_discord": "❌ Tvoj účet na Discorde bol zablokovaný administrátorským tímom O-SAVS.\nAk si myslíš, že tento zákaz bol udelený omylom, môžeš sa odvolať pripojením na podporný server {support}.",
        "banned_vrchat": "❌ Tvoj účet vo VRChate bol zablokovaný administrátorským tímom O-SAVS.\nAk si myslíš, že tento zákaz bol udelený omylom, môžeš sa odvolať pripojením na podporný server {support}.",
        "linked_discord": "❌ Tvoj účet na Discorde je už prepojený s VRChat ID (`{vrc_id}`).\nAk potrebuješ tento účet odpojiť, môžeš sa pripojiť na podporný server {support}.",
        "linked_vrchat": "❌ Účet vo VRChate (`{vrc_id}`) je už prepojený s iným používateľom Discordu.",
        "fetch_failed": "❌ Nepodarilo sa načítat dáta profilu VRChat. Skontroluj svoje užívateľské ID nebo to skúšaj neskôr.",
        "code_missing": "❌ Overovací kód **nebol nájdený** v biu tvojho profilu vo VRChate. Uisti sa, že bol zadaný správne.",
        "not_age_verified": "❌ Tvoj účet vo VRChate **nemá overený vek**. Vyžaduje sa oficiálne overenie VRChat 18+.",
        "verified": "✅ **Overenie dokončené!**\nTvoj vek bol overený na serveri **{guild}** a synchronizovaný so všetkými oprávnenými servermi O-SAVS.\nTeraz môžeš overovací kód zo svojho profilu vo VRChate odstrániť.",
        "linked": "✅ **Účet prepojený!**\nTvoje overenie veku vo VRChate bolo zaznamenané globálne. Ak sa ti na serveri **{guild}** nepriradila rola, uisti sa, že spĺňaš požiadavky na role.",
        "required_role": "❌ Skôr než si budeš môcť overiť vek na tomto serveri, musíš mať rolu {role}.",
        "maintenance": "⚠️ **Prebieha údržba**\nO-SAVS je momentálne v údržbe, preto je overenie veku dočasne nedostupné.\nSkús to prosím neskôr. Aktuality sa zverejňujú na podpornom serveri {support}.",
        "data_delete_prompt": "⚠️ **Vymazať tvoje údaje?**\nTýmto sa trvalo vymaže tvoj záznam overenia O-SAVS a odstráni sa tvoja overená rola zo **všetkých serverov, ktoré zdieľame**. Stratíš prístup ku kanálom s vekovým obmedzením na týchto serveroch, kým sa znova neoveríš.\n\nToto sa nedá vrátiť späť, ale kedykoľvek sa môžeš znova overiť.",
        "data_delete_servers": "**Servery, na ktorých ti bude overenie zrušené ({count}):**",
        "data_delete_more": "+{count} ďalších",
        "data_delete_ban_note": "Záznamy globálnych banov sa uchovávajú na ich presadzovanie a tento príkaz ich neovplyvňuje. Pozri si Zásady ochrany osobných údajov.",
        "data_delete_confirm_button": "Vymazať moje údaje",
        "data_delete_cancel_button": "Zrušiť",
        "data_delete_none": "ℹ️ **Nie je tu nič na vymazanie**\nO-SAVS nemá pre tvoj účet žiadny záznam overenia.",
        "data_delete_none_banned": "ℹ️ **Nie je tu nič na vymazanie**\nO-SAVS nemá pre tvoj účet žiadny záznam overenia. Záznamy globálnych banov sa uchovávajú na ich presadzovanie a nedajú sa vymazať týmto príkazom. Pozri si Zásady ochrany osobných údajov.",
        "data_delete_pending": "⚠️ **Už sa čaká**\nUž máš otvorené potvrdenie o vymazaní. Použi jeho tlačidlá alebo počkaj, kým vyprší.",
        "data_delete_cancelled": "✅ **Zrušené**\nNič sa nevymazalo.",
        "data_delete_expired": "⚠️ **Platnosť potvrdenia vypršala**\nNič sa nevymazalo. Spusti príkaz znova, ak chceš stále vymazať svoje údaje.",
        "data_delete_working": "⏳ **Vymazávajú sa tvoje údaje...**\nMôže to chvíľu trvať, ak so mnou zdieľaš veľa serverov.",
        "data_delete_done": "✅ **Údaje vymazané**\nZáznam tvojho overenia O-SAVS bol vymazaný a tvoja overená rola bola odstránená na **{removed}** serveri(-och).\nMôžeš sa kedykoľvek znova overiť pomocou tlačidla Overiť vek.",
        "data_delete_done_partial": "⚠️ **Údaje vymazané, niektoré role zostali**\nZáznam tvojho overenia O-SAVS bol vymazaný a tvoja overená rola bola odstránená na **{removed}** serveri(-och). Nepodarilo sa mi ju odstrániť na: {servers}\nPožiadaj personál daného servera o jej odstránenie. Môžeš sa kedykoľvek znova overiť pomocou tlačidla Overiť vek.",
        "data_delete_failed": "❌ **Niečo sa pokazilo**\nTvoje údaje sa nepodarilo vymazať a nič sa nezmenilo. Skús to znova alebo nás kontaktuj na podpornom serveri {support}.",
        "invalid_title": "Neplatný vstup!",
        "invalid_body": "Nepodarilo sa rozpoznať platné užívateľské ID VRChat.\nVlož **odkaz na svoj profil** (napr. `https://vrchat.com/home/user/usr_...`) alebo samotné **užívateľské ID** (`usr_...`).\nAk sa domnievaš, že ide o chybu, pomoc získaš na podpornom serveri {support}.\n\nZadal/a si: `{input}`",
    },
    "hi": {
        "banned_discord": "❌ O-SAVS की प्रशासनिक टीम द्वारा आपका Discord खाता प्रतिबंधित कर दिया गया है।\nयदि आपको लगता है कि यह प्रतिबंध गलती से लगाया गया है, तो आप {support} सपोर्ट सर्वर से जुड़कर अपील कर सकते हैं।",
        "banned_vrchat": "❌ O-SAVS की प्रशासनिक टीम द्वारा आपका VRChat खाता प्रतिबंधित कर दिया गया है।\nयदि आपको लगता है कि यह प्रतिबंध गलती से लगाया गया है, तो आप {support} सपोर्ट सर्वर से जुड़कर अपील कर सकते हैं।",
        "linked_discord": "❌ आपका Discord खाता पहले से ही VRChat ID (`{vrc_id}`) से जुड़ा हुआ है।\nयदि आपको इस खाते को अनलिंक करने की आवश्यकता है, तो आप {support} सपोर्ट सर्वर से जुड़ सकते हैं।",
        "linked_vrchat": "❌ VRChat खाता (`{vrc_id}`) पहले से ही किसी अन्य Discord उपयोगकर्ता से जुड़ा हुआ है।",
        "fetch_failed": "❌ VRChat प्रोफ़ाइल डेटा लाने में विफल। कृपया अपनी यूज़र ID सत्यापित करें या बाद में पुनः प्रयास करें।",
        "code_missing": "❌ आपके VRChat बायो में सत्यापन कोड **नहीं मिला**। सुनिश्चित करें कि आपने इसे सही ढंग से दर्ज किया है।",
        "not_age_verified": "❌ आपका VRChat खाता **आयु सत्यापित (age verified) नहीं है**। आधिकारिक VRChat 18+ सत्यापन आवश्यक है।",
        "verified": "✅ **सत्यापन पूर्ण!**\nआपको **{guild}** में आयु सत्यापित कर दिया गया है और सभी योग्य O-SAVS सर्वरों में सिंक कर दिया गया है।\nअब आप अपनी VRChat प्रोफ़ाइल से सत्यापन कोड हटा सकते हैं।",
        "linked": "✅ **खाता जोड़ा गया!**\nआपका VRChat आयु सत्यापन वैश्विक स्तर पर दर्ज कर लिया गया है। यदि आपको **{guild}** में भूमिका (role) नहीं मिली है, तो सुनिश्चित करें कि आप आवश्यक भूमिका पूर्वापेक्षाओं को पूरा करते हैं।",
        "required_role": "❌ इस सर्वर पर आयु सत्यापित करने से पहले आपके पास {role} भूमिका होनी चाहिए।",
        "maintenance": "⚠️ **रखरखाव के अधीन**\nO-SAVS वर्तमान में रखरखाव के अधीन है, इसलिए आयु सत्यापन अस्थायी रूप से अनुपलब्ध है।\nकृपया बाद में पुनः प्रयास करें। अपडेट {support} सपोर्ट सर्वर पर पोस्ट किए जाते हैं।",
        "data_delete_prompt": "⚠️ **अपना डेटा हटाएं?**\nइससे आपका O-SAVS सत्यापन रिकॉर्ड स्थायी रूप से हट जाएगा और **हमारे द्वारा साझा किए जाने वाले प्रत्येक सर्वर** से आपकी सत्यापित भूमिका (verified role) हटा दी जाएगी। जब तक आप फिर से सत्यापित नहीं करते, तब तक आप उन सर्वरों में आयु-प्रतिबंधित चैनलों तक पहुंच खो देंगे।\n\nइसे पूर्ववत नहीं किया जा सकता, लेकिन आप किसी भी समय फिर से सत्यापित कर सकते हैं।",
        "data_delete_servers": "**सर्वर जहां से आपका सत्यापन हटाया जाएगा ({count}):**",
        "data_delete_more": "+{count} और",
        "data_delete_ban_note": "वैश्विक प्रतिबंधों (global bans) के रिकॉर्ड को लागू रखने के लिए रखा जाता है और यह कमांड उन्हें प्रभावित नहीं करती है। गोपनीयता नीति देखें।",
        "data_delete_confirm_button": "मेरा डेटा हटाएं",
        "data_delete_cancel_button": "रद्द करें",
        "data_delete_none": "ℹ️ **हटाने के लिए कुछ नहीं है**\nO-SAVS के पास आपके खाते के लिए कोई सत्यापन रिकॉर्ड नहीं है।",
        "data_delete_none_banned": "ℹ️ **हटाने के लिए कुछ नहीं है**\nO-SAVS के पास आपके खाते के लिए कोई सत्यापन रिकॉर्ड नहीं है। वैश्विक प्रतिबंधों के रिकॉर्ड को लागू रखने के लिए रखा जाता है और इस कमांड से हटाया नहीं जा सकता। गोपनीयता नीति देखें।",
        "data_delete_pending": "⚠️ **पहले से प्रतीक्षा में है**\nआपके पास पहले से ही एक हटाने की पुष्टि खुली हुई है। इसके बटन का उपयोग करें, या इसके समाप्त होने की प्रतीक्षा करें।",
        "data_delete_cancelled": "✅ **रद्द कर दिया गया**\nकुछ भी नहीं हटाया गया।",
        "data_delete_expired": "⚠️ **पुष्टि की समय-सीमा समाप्त**\nकुछ भी नहीं हटाया गया। यदि आप अभी भी अपना डेटा हटाना चाहते हैं तो कमांड को दोबारा चलाएं।",
        "data_delete_working": "⏳ **आपका डेटा हटाया जा रहा है...**\nयदि आप मेरे साथ कई सर्वर साझा करते हैं तो इसमें थोड़ा समय लग सकता है।",
        "data_delete_done": "✅ **डेटा हटा दिया गया**\nआपका O-SAVS सत्यापन रिकॉर्ड हटा दिया गया है, और **{removed}** सर्वर(ों) से आपकी सत्यापित भूमिका हटा दी गई है।\nआप आयु सत्यापित करें बटन के साथ किसी भी समय फिर से सत्यापित कर सकते हैं।",
        "data_delete_done_partial": "⚠️ **डेटा हटा दिया गया, कुछ भूमिकाएं अभी भी बाकी हैं**\nआपका O-SAVS सत्यापन रिकॉर्ड हटा दिया गया है, और **{removed}** सर्वर(ों) से आपकी सत्यापित भूमिका हटा दी गई है। मैं इसे यहां नहीं हटा सका: {servers}\nउस सर्वर के स्टाफ से इसे हटाने के लिए कहें। आप आयु सत्यापित करें बटन के साथ किसी भी समय फिर से सत्यापित कर सकते हैं।",
        "data_delete_failed": "❌ **कुछ गलत हो गया**\nआपका डेटा हटाया नहीं जा सका, और कुछ भी बदला नहीं गया। कृपया पुनः प्रयास करें, या {support} सपोर्ट सर्वर में हमसे संपर्क करें।",
        "invalid_title": "अमान्य इनपुट!",
        "invalid_body": "एक मान्य VRChat यूज़र ID का पता नहीं लगाया जा सका。\nकृपया अपना **प्रोफ़ाइल लिंक** (उदा. `https://vrchat.com/home/user/usr_...`) या मूल **यूज़र ID** (`usr_...`) पेस्ट करें。\nयदि आपको लगता है कि यह एक त्रुटि है तो आप {support} सपोर्ट सर्वर पर सहायता प्राप्त कर सकते हैं。\n\nआपने दर्ज किया: `{input}`",
    },
    "el": {
        "banned_discord": "❌ Ο λογαριασμός σας στο Discord αποκλείστηκε από την ομάδα διαχείρισης του O-SAVS.\nΕάν πιστεύετε ότι αυτός ο αποκλεισμός έγινε κατά λάθος, μπορείτε να κάνετε έφεση συμμετέχοντας στον διακομιστή υποστήριξης {support}.",
        "banned_vrchat": "❌ Ο λογαριασμός σας στο VRChat αποκλείστηκε από την ομάδα διαχείρισης του O-SAVS.\nΕάν πιστεύετε ότι αυτός ο αποκλεισμός έγινε κατά λάθος, μπορείτε να κάνετε έφεση συμμετέχοντας στον διακομιστή υποστήριξης {support}.",
        "linked_discord": "❌ Ο λογαριασμός σας στο Discord είναι ήδη συνδεδεμένος με το VRChat ID (`{vrc_id}`).\nΕάν χρειάζεται να αποσυνδέσετε αυτόν τον λογαριασμό, μπορείτε να συνδεθείτε στον διακομιστή υποστήριξης {support}.",
        "linked_vrchat": "❌ Ο λογαριασμός VRChat (`{vrc_id}`) είναι ήδη συνδεδεμένος με άλλον χρήστη του Discord.",
        "fetch_failed": "❌ Ατυχία ανάκτησης δεδομένων προφίλ VRChat. Επιβεβαιώστε το User ID σας ή δοκιμάστε ξανά αργότερα.",
        "code_missing": "❌ Ο κωδικός επαλήθευσης **δεν βρέθηκε** στο βιογραφικό του VRChat σας. Βεβαιωθείτε ότι τον πληκτρολογήσατε σωστά.",
        "not_age_verified": "❌ Ο λογαριασμός σας στο VRChat **δεν είναι επαληθευμένος ως προς την ηλικία**. Απαιτείται επίσημη επαλήθευση VRChat 18+.",
        "verified": "✅ **Η επαλήθευση ολοκληρώθηκε!**\nΗ ηλικία σας επαληθεύτηκε στο **{guild}** και συγχρονίστηκε σε όλους τους κατάλληλους διακομιστές O-SAVS.\nΤώρα μπορείτε να αφαιρέσετε τον κωδικό επαλήθευσης από το προφίλ σας στο VRChat.",
        "linked": "✅ **Ο λογαριασμός συνδέθηκε!**\nΗ επαλήθευση ηλικίας σας στο VRChat καταγράφηκε παγκόσμια. Εάν δεν λάβατε τον ρόλο στο **{guild}**, βεβαιωθείτε ότι πληροίτε τυχόν απαιτούμενες προϋποθέσεις ρόλων.",
        "required_role": "❌ Πρέπει να έχετε τον ρόλο {role} προτού μπορέσετε να επαληθεύσετε την ηλικία σας σε αυτόν τον διακομιστή.",
        "maintenance": "⚠️ **Υπό συντήρηση**\nΤο O-SAVS βρίσκεται επί του παρόντος υπό συντήρηση, οπότε η επαλήθευση ηλικίας δεν είναι προσωρινά διαθέσιμη.\nΔοκιμάστε ξανά αργότερα. Οι ενημερώσεις δημοσιεύονται στον διακομιστή υποστήριξης {support}.",
        "data_delete_prompt": "⚠️ **Διαγραφή των δεδομένων σας;**\nΑυτό θα διαγράψει οριστικά το αρχείο επαλήθευσης O-SAVS και θα αφαιρέσει τον επαληθευμένο ρόλο σας από **κάθε διακομιστή που μοιραζόμαστε**. Θα χάσετε την πρόσβαση σε κανάλια περιορισμένης ηλικίας σε αυτούς τους διακομιστές μέχρι να επαληθευτείτε ξανά.\n\nΑυτό δεν μπορεί να αναιρεθεί, αλλά μπορείτε να επαληθευτείτε ξανά ανά πάσα στιγμή.",
        "data_delete_servers": "**Διακομιστές στους οποίους θα καταργηθεί η επαλήθευση ({count}):**",
        "data_delete_more": "+ακόμη {count}",
        "data_delete_ban_note": "Τα αρχεία των παγκόσμιων αποκλεισμών διατηρούνται για την επιβολή τους και δεν επηρεάζονται από αυτήν την εντολή. Δείτε την Πολιτική Απορρήτου.",
        "data_delete_confirm_button": "Διαγραφή των δεδομένων μου",
        "data_delete_cancel_button": "Ακύρωση",
        "data_delete_none": "ℹ️ **Τίποτα προς διαγραφή**\nΤο O-SAVS δεν διαθέτει αρχείο επαλήθευσης για τον λογαριασμό σας.",
        "data_delete_none_banned": "ℹ️ **Τίποτα προς διαγραφή**\nΤο O-SAVS δεν διαθέτει αρχείο επαλήθευσης για τον λογαριασμό σας. Τα αρχεία των παγκόσμιων αποκλεισμών διατηρούνται για την επιβολή τους και δεν μπορούν να διαγραφούν με αυτήν την εντολή. Δείτε την Πολιτική Απορρήτου.",
        "data_delete_pending": "⚠️ **Ήδη σε αναμονή**\nΈχετε ήδη ανοιχτή μια επιβεβαίωση διαγραφής. Χρησιμοποιήστε τα κουμπιά της ή περιμένετε να λήξει.",
        "data_delete_cancelled": "✅ **Ακurώθηκε**\nΔεν διαγράφηκε τίποτα.",
        "data_delete_expired": "⚠️ **Η επιβεβαίωση έληξε**\nΔεν διαγράφηκε τίποτα. Εκτελέστε την εντολή ξανά εάν εξακολουθείτε να θέλετε να διαγράψετε τα δεδομένα σας.",
        "data_delete_working": "⏳ **Διαγραφή των δεδομένων σας...**\nΑυτό μπορεί να πάρει λίγο χρόνο εάν μοιράζεστε πολλούς διακομιστές μαζί μου.",
        "data_delete_done": "✅ **Τα δεδομένα διαγράφηκαν**\nΤο αρχείο επαλήθευσης O-SAVS διαγράφηκε και ο επαληθευμένος ρόλος σας αφαιρέθηκε σε **{removed}** διακομιστή(-ές).\nΜπορείτε να επαληθευτείτε ξανά ανά πάσα στιγμή με το κουμπί Επαλήθευση ηλικίας.",
        "data_delete_done_partial": "⚠️ **Τα δεδομένα διαγράφηκαν, ορισμένοι ρόλοι παραμένουν**\nΤο αρχείο επαλήθευσης O-SAVS διαγράφηκε και ο επαληθευμένος ρόλος σας αφαιρέθηκε σε **{removed}** διακομιστή(-ές). Δεν μπόρεσα να τον αφαιρέσω στο: {servers}\nΖητήστε από το προσωπικό αυτού του διακομιστή να τον αφαιρέσει. Μπορείτε να επαληθευτείτε ξανά ανά πάσα στιγμή με το κουμπί Επαλήθευση ηλικίας.",
        "data_delete_failed": "❌ **Κάτι πήγε στραβά**\nΔεν ήταν δυνατή η διαγραφή των δεδομένων σας και τίποτα δεν άλλαξε. Δοκιμάστε ξανά ή επικοινωνήστε μαζί μας στον διακομιστή υποστήριξης {support}.",
        "invalid_title": "Μη έγκυρη εισαγωγή!",
        "invalid_body": "Δεν ήταν δυνατός ο εντοπισμός έγκυρου User ID VRChat.\nΠαρακαλώ επικολλήστε τον **σύνδεσμο προφίλ** σας (π.χ. `https://vrchat.com/home/user/usr_...`) ή το ακατέργαστο **User ID** (`usr_...`).\nΕάν πιστεύετε ότι πρόκειται για σφάλμα, μπορείτε να λάβετε βοήθεια στον διακομιστή υποστήριξης {support}.\n\nΚαταχωρίσατε: `{input}`",
    },
    "da": {
        "banned_discord": "❌ Din Discord-konto blev udelukket af administrationsteamet for O-SAVS.\nHvis du mener, at denne udelukkelse er sket ved en feiltagelse, kan du appellere ved at deltage i supportserveren {support}.",
        "banned_vrchat": "❌ Din VRChat-konto blev udelukket af administrationsteamet for O-SAVS.\nHvis du mener, at denne udelukkelse er sket ved en feiltagelse, kan du appellere ved at deltage i supportserveren {support}.",
        "linked_discord": "❌ Din Discord-konto er allerede knyttet til VRChat-ID (`{vrc_id}`).\nHvis du har brug for at fjerne denne tilknytning, kan du deltage i supportserveren {support}.",
        "linked_vrchat": "❌ VRChat-kontoen (`{vrc_id}`) er allerede knyttet til en anden Discord-bruger.",
        "fetch_failed": "❌ Kunne ikke hente VRChat-profildata. Bekræft venligst dit bruger-ID, eller prøv igen senere.",
        "code_missing": "❌ Verifikationskoden blev **ikke fundet** i din VRChat-bio. Sørg for, at du indtastede den korrekt.",
        "not_age_verified": "❌ Din VRChat-konto er **ikke aldersverificeret**. Officiell VRChat 18+-verifikation er påkrævet.",
        "verified": "✅ **Verifikation fuldført!**\nDin alder er blevet verificeret i **{guild}** og synkroniseret på tværs af alle berettigede O-SAVS-servere.\nDu kan nu fjerne verifikationskoden fra din VRChat-profil.",
        "linked": "✅ **Konto tilknyttet!**\nDin VRChat-aldersverifikation er blevet registreret globalt. Hvis du ikke modtog rollen i **{guild}**, skal du sikre dig, at du opfylder eventuelle påkrævede rollekrav.",
        "required_role": "❌ Du skal have rollen {role}, før du kan aldersverificere dig på denne server.",
        "maintenance": "⚠️ **Under vedligeholdelse**\nO-SAVS er i øjeblikket under vedligeholdelse, så aldersverifikation er midlertidigt utilgængelig.\nPrøv igen senere. Opdateringer opslås i supportserveren {support}.",
        "data_delete_prompt": "⚠️ **Slet dine data?**\nDette vil permanent slette din O-SAVS-verifikationspost og fjerne din verificerede rolle fra **hver server, vi deler**. Du vil miste adgangen til aldersbegrænsede kanaler på disse servere, indtil du verificerer dig igen.\n\nDette kan ikke gøres om, men du kan verificere dig igen når som helst.",
        "data_delete_servers": "**Servere, hvor du vil blive afverificeret ({count}):**",
        "data_delete_more": "+{count} mere",
        "data_delete_ban_note": "Registreringer af globale udelukkelser gemmes for at håndhæve dem og påvirkes ikke af denne kommando. Se privatlivspolitikken.",
        "data_delete_confirm_button": "Slet mine data",
        "data_delete_cancel_button": "Annuller",
        "data_delete_none": "ℹ️ **Intet at slette**\nO-SAVS har ingen verifikationspost for din konto.",
        "data_delete_none_banned": "ℹ️ **Intet at slette**\nO-SAVS har ingen verifikationspost for din konto. Registreringer af globale udelukkelser gemmes for at håndhæve dem og kan ikke slettes med denne kommando. Se privatlivspolitikken.",
        "data_delete_pending": "⚠️ **Allerede i gang**\nDu har allerede en åben slettebekræftelse. Brug dens knapper, eller vent på, at den udløber.",
        "data_delete_cancelled": "✅ **Annulleret**\nIntet blev slettet.",
        "data_delete_expired": "⚠️ **Bekræftelse udløbet**\nIntet blev slettet. Kør kommandoen igen, hvis du stadig vil slette dine data.",
        "data_delete_working": "⏳ **Sletter dine data...**\nDette kan tage et øjeblik, hvis du deler mange servere med mig.",
        "data_delete_done": "✅ **Data slettet**\nDin O-SAVS-verifikationspost er blevet slettet, og din verificerede rolle blev fjernet i **{removed}** server(e).\nDu kan verificere dig igen når som helst med knappen Bekræft alder.",
        "data_delete_done_partial": "⚠️ **Data slettet, nogle roller består**\nDin O-SAVS-verifikationspost er blevet slettet, og din verificerede rolle blev fjernet i **{removed}** server(e). Jeg kunne ikke fjerne den i: {servers}\nBed den servers personale om at fjerne den. Du kan verificere dig igen når som helst med knappen Bekræft alder.",
        "data_delete_failed": "❌ **Noget gik galt**\nDine data kunne ikke slettes, og intet blev ændret. Prøv venligst igen, eller kontakt os på supportserveren {support}.",
        "invalid_title": "Ugyldigt input!",
        "invalid_body": "Kunne ikke registrere et gyldigt VRChat-bruger-ID.\nIndsæt venligst dit **profillink** (f.eks. `https://vrchat.com/home/user/usr_...`) eller råt **bruger-ID** (`usr_...`).\nHvis du mener, at dette er en fejl, kan du få assistance i supportserveren {support}.\n\nDu indtastede: `{input}`",
    },
    "nb": {
        "banned_discord": "❌ Discord-kontoen din ble utestengt av administrasjonsteamet for O-SAVS.\nHvis du mener at denne utestengelsen ble gitt ved en feiltakelse, kan du anke ved å bli med på supportserveren {support}.",
        "banned_vrchat": "❌ VRChat-kontoen din ble utestengt av administrasjonsteamet for O-SAVS.\nHvis du mener at denne utestengelsen ble gitt ved en feiltakelse, kan du anke ved å bli med på supportserveren {support}.",
        "linked_discord": "❌ Discord-kontoen din er allerede knyttet til VRChat-ID (`{vrc_id}`).\nHvis du trenger å oppheve denne tilknytningen, kan du bli med på supportserveren {support}.",
        "linked_vrchat": "❌ VRChat-kontoen (`{vrc_id}`) er allerede knyttet til en annen Discord-bruker.",
        "fetch_failed": "❌ Klarte ikke å hente VRChat-profildata. Vennligst sjekk bruker-ID-en din eller prøv igjen senere.",
        "code_missing": "❌ Verifikasjonskoden ble **ikke funnet** i din VRChat-bio. Sørg for at du skrev den inn riktig.",
        "not_age_verified": "❌ VRChat-kontoen din er **ikke aldersverifisert**. Offisiell VRChat 18+-verifisering er påkrevd.",
        "verified": "✅ **Verifisering fullført!**\nAlderen din har blitt verifisert på **{guild}** og synkronisert på tvers av alle berettigede O-SAVS-servere.\nDu kan nå fjerne verifikasjonskoden fra VRChat-profilen din.",
        "linked": "✅ **Konto tilknyttet!**\nVRChat-aldersverifiseringen din har blitt registrert globalt. Hvis du ikke mottok rollen på **{guild}**, må du sørge for at du oppfyller eventuelle påkrevde rollekrav.",
        "required_role": "❌ Du må ha rollen {role} før du kan aldersverifisere deg på denne serveren.",
        "maintenance": "⚠️ **Under vedlikehold**\nO-SAVS er for tiden under vedlikehold, så aldersverifisering er midlertidig utilgjengelig.\nVennligst prøv igjen senere. Oppdateringer legges ut på supportserveren {support}.",
        "data_delete_prompt": "⚠️ **Slette dine data?**\nDette vil permanent slette O-SAVS-verifikasjonsloggen din og fjerne den verifiserte rollen din fra **hver server vi deler**. Du vil miste tilgangen til aldersbegrensede kanaler på disse servere til du verifiserer deg på nytt.\n\nDette kan ikke angres, men du kan verifisere deg på nytt når som helst.",
        "data_delete_servers": "**Servere du vil bli avverifisert på ({count}):**",
        "data_delete_more": "+{count} til",
        "data_delete_ban_note": "logger over globale utestengelser beholde for å håndheve dem og påvirkes ikke av denne kommandoen. Se personvernerklæringen.",
        "data_delete_confirm_button": "Slett mine data",
        "data_delete_cancel_button": "Avbryt",
        "data_delete_none": "ℹ️ **Ingenting å slette**\nO-SAVS har ingen verifikasjonslogg for kontoen din.",
        "data_delete_none_banned": "ℹ️ **Ingenting å slette**\nO-SAVS har ingen verifikasjonslogg for kontoen din. Logger over globale utestengelser beholde for å håndheve dem og kan ikke slettes med denne kommandoen. Se personvernerklæringen.",
        "data_delete_pending": "⚠️ **Allerede ventende**\nDu har allerede en åpen slettebekreftelse. Bruk knappene dens, eller vent til den utløper.",
        "data_delete_cancelled": "✅ **Avbrutt**\nIngenting ble slettet.",
        "data_delete_expired": "⚠️ **Bekreftelsen utløp**\nIngenting ble slettet. Kjør kommandoen igjen hvis du fremdeles vil slette dataene dine.",
        "data_delete_working": "⏳ **Sletter dataene dine...**\nDette kan ta litt tid hvis du deler mange servere med meg.",
        "data_delete_done": "✅ **Data slettet**\nO-SAVS-verifikasjonsloggen din har blitt slettet, og den verifiserte rollen din ble fjernet i **{removed}** server(e).\nDu kan verifisere deg på nytt når som helst med knappen Bekreft alder.",
        "data_delete_done_partial": "⚠️ **Data slettet, noen roller gjenstår**\nO-SAVS-verifikasjonsloggen din har blitt slettet, og den verifiserte rollen din ble fjernet i **{removed}** server(e). Jeg klarte ikke å fjerne den i: {servers}\nBe staben på den serveren om å fjerne den. Du kan verifisere deg på nytt når som helst med knappen Bekreft alder.",
        "data_delete_failed": "❌ **Noe gikk galt**\nDataene dine kunne ikke slettes, og ingenting ble endret. Prøv igjen, eller kontakt oss på supportserveren {support}.",
        "invalid_title": "Ugyldig inndata!",
        "invalid_body": "Klarte ikke å oppdage en gyldig VRChat-bruker-ID.\nVennligst lim inn **profillinken** din (f.eks. `https://vrchat.com/home/user/usr_...`) eller ren **bruker-ID** (`usr_...`).\nHvis du tror dette er en feil, kan du få hjelp på supportserveren {support}.\n\nDu skrev inn: `{input}`",
    },
    "fa": {
        "banned_discord": "❌ حساب Discord شما توسط تیم مدیریتی O-SAVS مسدود شد.\nاگر فکر می‌کنید این مسدودسازی به اشتباه انجام شده است، می‌توانید با پیوستن به سرور پشتیبانی {support} درخواست تجدیدنظر کنید.",
        "banned_vrchat": "❌ حساب VRChat شما توسط تیم مدیریتی O-SAVS مسدود شد.\nاگر فکر می‌کنید این مسدودسازی به اشتباه انجام شده است، می‌توانید با پیوستن به سرور پشتیبانی {support} درخواست تجدیدنظر کنید.",
        "linked_discord": "❌ حساب Discord شما در حال حاضر به شناسه VRChat (`{vrc_id}`) متصل است.\nاگر نیاز به لغو اتصال این حساب دارید، می‌توانید به سرور پشتیبانی {support} بپیوندید.",
        "linked_vrchat": "❌ حساب VRChat (`{vrc_id}`) قبلاً به کاربر دیگری در Discord متصل شده است.",
        "fetch_failed": "❌ دریافت داده‌های پروفایل VRChat ناموفق بود. لطفاً شناسه کاربر خود را بررسی کنید یا بعداً دوباره تلاش کنید.",
        "code_missing": "❌ کد تأیید در بیو (bio) VRChat شما **یافت نشد**. مطمئن شوید که آن را به درستی وارد کرده‌اید.",
        "not_age_verified": "❌ حساب VRChat شما **تأیید سن نشده است**. تأیید رسمی ۱۸+ VRChat الزامی است.",
        "verified": "✅ **تأیید کامل شد!**\nسن شما در **{guild}** تأیید شد و در تمامی سرورهای واجد شرایط O-SAVS همگام‌سازی گردید.\nاکنون می‌توانید کد تأیید را از پروفایل VRChat خود حذف کنید.",
        "linked": "✅ **حساب متصل شد!**\nتأیید سن VRChat شما به صورت سراسری ثبت شد. اگر نقش خود را در **{guild}** دریافت نکرده‌اید، مطمئن شوید که پیش‌نیازهای نقش مورد نظر را دارا هستید.",
        "required_role": "❌ شما باید نقش {role} را داشته باشید تا بتوانید سن خود را در این سرور تأیید کنید.",
        "maintenance": "⚠️ **در حال تعمیر و نگهداری**\nO-SAVS در حال حاضر در حال تعمیر و نگهداری است، بنابراین تأیید سن به طور موقت در دسترس نیست.\nلطفاً بعداً دوباره تلاش کنید. به‌روزرسانی‌ها در سرور پشتیبانی {support} منتشر می‌شوند.",
        "data_delete_prompt": "⚠️ **حذف داده‌های شما؟**\nاین کار سابقه تأیید O-SAVS شما را به طور دائم حذف می‌کند و نقش تأییدشده شما را از **هر سروری که با هم داریم** حذف می‌کند. شما دسترسی به کانال‌های محدودشده به سن را در آن سرورها از دست خواهید داد تا زمانی که دوباره تأیید کنید.\n\nاین کار غیرقابل بازگشت است، اما می‌توانید در هر زمان دوباره تأیید کنید.",
        "data_delete_servers": "**سرورهایی که از آن‌ها خروج تأیید خواهید شد ({count}):**",
        "data_delete_more": "+{count} مورد دیگر",
        "data_delete_ban_note": "سوابق محرومیت‌های سراسری برای اجرای آن‌ها نگه داشته می‌شوند و تحت تأثیر این دستور قرار نمی‌گیرند. سیاست حفظ حریم خصوصی را ببینید.",
        "data_delete_confirm_button": "حذف داده‌های من",
        "data_delete_cancel_button": "لغو",
        "data_delete_none": "ℹ️ **چیزی برای حذف وجود ندارد**\nO-SAVS هیچ سابقه تأییدی برای حساب شما ندارد.",
        "data_delete_none_banned": "ℹ️ **چیزی برای حذف وجود ندارد**\nO-SAVS هیچ سابقه تأییدی برای حساب شما ندارد. سوابق محرومیت‌های سراسری برای اجرای آن‌ها نگه داشته می‌شوند و با این دستور قابل حذف نیستند. سیاست حفظ حریم خصوصی را ببینید.",
        "data_delete_pending": "⚠️ **از قبل در انتظار است**\nشما از قبل یک تأیید حذف باز دارید. از دکمه‌های آن استفاده کنید یا منتظر بمانید تا منقضی شود.",
        "data_delete_cancelled": "✅ **لغو شد**\nچیزی حذف نشد.",
        "data_delete_expired": "⚠️ **تأیید منقضی شد**\nچیزی حذف نشد. اگر همچنان می‌خواهید داده‌های خود را حذف کنید، دستور را دوباره اجرا کنید.",
        "data_delete_working": "⏳ **در حال حذف داده‌های شما...**\nاگر سرورهای زیادی را با من به اشتراک بگذارید، این کار ممکن است کمی طول بکشد.",
        "data_delete_done": "✅ **داده‌ها حذف شدند**\nسابقه تأیید O-SAVS شما حذف شد و نقش تأییدشده شما در **{removed}** سرور حذف گردید.\nمی‌توانید در هر زمان با دکمه تأیید سن دوباره تأیید کنید.",
        "data_delete_done_partial": "⚠️ **داده‌ها حذف شدند، برخی از نقش‌ها باقی مانده‌اند**\nسابقه تأیید O-SAVS شما حذف شد و نقش تأییدشده شما در **{removed}** سرور حذف گردید. نتوانستم آن را در این موارد حذف کنم: {servers}\nاز کادر آن سرور بخواهید آن را حذف کند. می‌توانید در هر زمان با دکمه تأیید سن دوباره تأیید کنید.",
        "data_delete_failed": "❌ **مشکلی پیش آمد**\nداده‌های شما قابل حذف نبودند و هیچ چیزی تغییر نکرد. لطفاً دوباره تلاش کنید یا در سرور پشتیبانی {support} با ما تماس بگیرید.",
        "invalid_title": "ورودی نامعتبر!",
        "invalid_body": "شناسه کاربر معتبری از VRChat تشخیص داده نشد.\nلطفاً **لینک پروفایل** خود (مثلاً `https://vrchat.com/home/user/usr_...`) یا **شناسه کاربر** خالص (`usr_...`) را وارد کنید.\nاگر فکر می‌کنید این یک خطا است، می‌توانید از سرور پشتیبانی {support} کمک بگیرید.\n\nورودی شما: `{input}`",
    },
    "sr": {
        "banned_discord": "❌ Ваш Discord налог је блокирао административни тим за O-SAVS.\nАко верујете da је ова забрана издата грешком, можете поднети жалбу тако što ћете се придружити серверу за подршку {support}.",
        "banned_vrchat": "❌ Ваш VRChat налог је блокирао административни тим за O-SAVS.\nАко верујете da је ова забрана издата грешком, можете поднети жалбу тако што ћете се придружити серверу за подршку {support}.",
        "linked_discord": "❌ Ваш Discord налог је већ повезан са VRChat ID-ом (`{vrc_id}`).\nАко треба да опозовете везу овог налога, можете се придружити серверу за подршку {support}.",
        "linked_vrchat": "❌ VRChat налог (`{vrc_id}`) је већ повезан са другим Discord корисником.",
        "fetch_failed": "❌ Неуспешно преузимање података VRChat профила. Молимо проверите свој кориснички ID или покушајте поново касније.",
        "code_missing": "❌ Код за верификацију **није пронађен** у вашем VRChat био-у. Уверите се да сте га унели тачно.",
        "not_age_verified": "❌ Ваш VRChat налог **није верификован по годинама**. Званична VRChat 18+ верификација је обавезна.",
        "verified": "✅ **Верификација завршена!**\nВаше године су верификоване на **{guild}** и синхронизоване са свим прикладним O-SAVS серверима.\nСада можете уклонити код за верификацију из свог VRChat профила.",
        "linked": "✅ **Налог повезан!**\nВаша верификација година у VRChat-у је забележена глобално. Ако нисте добили улогу у **{guild}**, уверите се да испуњавате све захтеве за улоге.",
        "required_role": "❌ Морате имати улогу {role} пре него што можете верификовати године на овом серверу.",
        "maintenance": "⚠️ **У току је одржавање**\nO-SAVS је тренутно у фази одржавања, па је верификација година привремено недоступна.\nПокушајте поново касније. Ажурирања се објављују на серверу за подршку {support}.",
        "data_delete_prompt": "⚠️ **Обриши своје податке?**\nОво ће траjno обрисати ваш O-SAVS запис о верификацији и уклонити вашу верификовану улогу са **сваког сервера који делимо**. Изгубићете приступ каналима са ограничењем година на тим серверима док се поново не верификујете.\n\nОво se не може опозвати, али се можете поново верификовати у било ком тренутку.",
        "data_delete_servers": "**Сервери на којима ће вам верификација бити уклоњена ({count}):**",
        "data_delete_more": "+још {count}",
        "data_delete_ban_note": "Записи о глобалним забранама се чувају ради њихового спровођења и ова команда не утиче на њих. Погледајте Политику приватности.",
        "data_delete_confirm_button": "Обриши моје податке",
        "data_delete_cancel_button": "Откажи",
        "data_delete_none": "ℹ️ **Нема шта да се обрише**\nO-SAVS нема запис о верификацији за ваш налог.",
        "data_delete_none_banned": "ℹ️ **Нема шта да се обрише**\nO-SAVS нема запис о верификацији за ваш налог. Записи о глобалним забранама се чувају ради њиховог спровођења и не могу се обрисати овом командом. Погледајте Политику приватности.",
        "data_delete_pending": "⚠️ **Већ се чека**\nВећ имате отворену потврду брисања. Користите њена дугмад или сачекајте да истекне.",
        "data_delete_cancelled": "✅ **Отказано**\nНишта nije обрисано.",
        "data_delete_expired": "⚠️ **Потврда је истекла**\nНишта nije обрисано. Поново покрените команду ако и даље желите да обриšete своје податке.",
        "data_delete_working": "⏳ **Брисање ваших података...**\nОво може потрајати ако делите много сервера са мном.",
        "data_delete_done": "✅ **Подаци обрисани**\nВаш O-SAVS запис о верификацији је обрисан, а верификована улога је уклоњена на **{removed}** сервер(а).\nМожете се поново верификовати у било ком тренутку помоћу дугмета Верификуј године.",
        "data_delete_done_partial": "⚠️ **Подаци обрисани, неке улоге су остале**\nВаш O-SAVS запис о верификацији је обрисан, а верификована улога је уклоњена на **{removed}** сервер(а). Нисам могао да je уклоним у: {servers}\nЗатражите од особља тог сервера да је уклони. Можете се поново верификовати у било ком тренутку помоћу дугмета Верификуј године.",
        "data_delete_failed": "❌ **Нешто је пошло наопако**\nВаши подаци нису могли бити обрисани и ништа nije промењено. Молимо покушајте поново или нас контактирајте на серверу за подршку {support}.",
        "invalid_title": "Неважећи унос!",
        "invalid_body": "Није могуће открити важећи VRChat кориснички ID.\nМолимо налепите **линк профила** (нпр. `https://vrchat.com/home/user/usr_...`) или сирови **кориснички ID** (`usr_...`).\nАко верујете da је ovo грешка, можете добити помоћ на серверу за подршку {support}.\n\nУнели сте: `{input}`",
    },
    "hr": {
        "banned_discord": "❌ Vaš Discord račun blokirao je administrativni tim za O-SAVS.\nAko vjerujete da je ova zabrana izdana greškom, možete se žaliti pridruživanjem poslužitelju za podršku {support}.",
        "banned_vrchat": "❌ Vaš VRChat račun blokirao je administrativni tim za O-SAVS.\nAko vjerujete da je ova zabrana izdana greškom, možete se žaliti pridruživanjem poslužitelju za podršku {support}.",
        "linked_discord": "❌ Vaš Discord račun je već povezan s VRChat ID-jem (`{vrc_id}`).\nAko trebate poništiti vezu ovog računa, možete se pridružiti poslužitelju za podršku {support}.",
        "linked_vrchat": "❌ VRChat račun (`{vrc_id}`) je već povezan s drugim Discord korisnikom.",
        "fetch_failed": "❌ Neuspješno dohvaćanje podataka VRChat profila. Molimo provjerite svoj korisnički ID ili pokušajte ponovno kasnije.",
        "code_missing": "❌ Kod za potvrđivanje **nije pronađen** u vašem VRChat biou. Provjerite jeste li ga unijeli točno.",
        "not_age_verified": "❌ Vaš VRChat račun **nije potvrđene dobi**. Obavezna je službena VRChat 18+ potvrda.",
        "verified": "✅ **Potvrđivanje završeno!**\nVaša dob je potvrđena na **{guild}** i sinkronizirana na svim prihvatljivim O-SAVS poslužiteljima.\nSada možete ukloniti kod za potvrđivanje iz svog VRChat profila.",
        "linked": "✅ **Račun povezan!**\nVaša VRChat potvrda dobi zabilježena je globalno. Ako niste primili ulogu u **{guild}**, provjerite ispunjavate li sve potrebne preduvjete za uloge.",
        "required_role": "❌ Morate imati ulogu {role} prije nego što možete potvrditi svoju dob na ovom poslužitelju.",
        "maintenance": "⚠️ **U tijeku je održavanje**\nO-SAVS je trenutno u fazi održavanja, stoga je potvrđivanje dobi privremeno nedostupno.\nPokušajte ponovno kasnije. Ažuriranja se objavljuju na poslužitelju za podršku {support}.",
        "data_delete_prompt": "⚠️ **Izbrisati svoje podatke?**\nOvo će trajno izbrisati vaš zapis o potvrdi O-SAVS i ukloniti vašu potvrđenu ulogu sa **svakog poslužitelja koji dijelimo**. Izgubit ćete pristup kanalima s ograničenjem dobi na tim poslužiteljima dok se ponovno ne potvrdite.\n\nOvo se ne može poništiti, ali se možete ponovno potvrditi u bilo kojem trenutku.",
        "data_delete_servers": "**Poslužitelji na kojima će vam potvrda biti uklonjena ({count}):**",
        "data_delete_more": "+još {count}",
        "data_delete_ban_note": "Zapisi o globalnim zabranama čuvaju se radi njihove provedbe i na njih ne utječe ova naredba. Pogledajte Pravila o privatnosti.",
        "data_delete_confirm_button": "Izbriši moje podatke",
        "data_delete_cancel_button": "Odustani",
        "data_delete_none": "ℹ️ **Nema ništa za brisanje**\nO-SAVS nema zapis o potvrđivanju za vaš račun.",
        "data_delete_none_banned": "ℹ️ **Nema ništa za brisanje**\nO-SAVS nema zapis o potvrđivanju za vaš račun. Zapisi o globalnim zabranama čuvaju se radi njihove provedbe i ne mogu se izbrisati ovom naredbom. Pogledajte Pravila o privatnosti.",
        "data_delete_pending": "⚠️ **Već se čeka**\nVeć imate otvorenu potvrdu brisanja. Upotrijebite njezine gumbove ili pričekajte da istekne.",
        "data_delete_cancelled": "✅ **Otkazano**\nNišta nije izbrisano.",
        "data_delete_expired": "⚠️ **Potvrda je istekla**\nNišta nije izbrisano. Pokrenite naredbu ponovno ako i dalje želite izbrisati svoje podatke.",
        "data_delete_working": "⏳ **Brisanje vaših podataka...**\nOvo može potrajati malo ako dijelite mnogo poslužitelja sa mnom.",
        "data_delete_done": "✅ **Podaci izbrisani**\nVaš zapis o potvrdi O-SAVS je izbrisan, a potvrđena uloga je uklonjena na **{removed}** poslužitelja.\nMožete se ponovno potvrditi u bilo kojem trenutku pomoću gumba Potvrdi dob.",
        "data_delete_done_partial": "⚠️ **Podaci izbrisani, neke uloge su ostale**\nVaš zapis o potvrdi O-SAVS je izbrisan, a potvrđena uloga je uklonjena na **{removed}** poslužitelja. Nisam ju mogao ukloniti u: {servers}\nZatražite od osoblja tog poslužitelja da ju ukloni. Možete se ponovno potvrditi u bilo kojem trenutku pomoću gumba Potvrdi dob.",
        "data_delete_failed": "❌ **Nešto je pošlo po zlu**\nVaši podaci se nisu mogli izbrisati i ništa nije promijenjeno. Molimo pokušajte ponovno ili nas kontaktirajte na poslužitelju za podršku {support}.",
        "invalid_title": "Nevažeći unos!",
        "invalid_body": "Nije moguće otkriti valjani VRChat korisnički ID.\nMolimo zalijepite **poveznicu profila** (npr. `https://vrchat.com/home/user/usr_...`) ili sirovi **korisnički ID** (`usr_...`).\nAko vjerujete da je ovo pogreška, možete dobiti pomoć na poslužitelju za podršku {support}.\n\nUnijeli ste: `{input}`",
    },
    "bn": {
        "banned_discord": "❌ O-SAVS প্রশাসন টিম দ্বারা আপনার Discord অ্যাকাউন্টটি নিষিদ্ধ করা হয়েছে।\nযদি আপনার বিশ্বাস হয় যে এই নিষেধাজ্ঞা ভুলবশত জারি করা হয়েছে, তবে আপনি {support} সাপোর্ট সার্ভারে যোগ দিয়ে আপিল করতে পারেন।",
        "banned_vrchat": "❌ O-SAVS প্রশাসন টিম দ্বারা আপনার VRChat অ্যাকাউন্টটি নিষিদ্ধ করা হয়েছে।\nযদি আপনার বিশ্বাস হয় যে এই নিষেধাজ্ঞা ভুলবশত জারি করা হয়েছে, তবে আপনি {support} সাপোর্ট সার্ভারে যোগ দিয়ে আপিল করতে পারেন।",
        "linked_discord": "❌ আপনার Discord অ্যাকাউন্টটি ইতিমধ্যে VRChat ID (`{vrc_id}`)-এর সাথে যুক্ত রয়েছে।\nযদি আপনার এই অ্যাকাউন্টটি আনলিংক করার প্রয়োজন হয়, তবে আপনি {support} সাপোর্ট সার্ভারে যোগ দিতে পারেন।",
        "linked_vrchat": "❌ VRChat অ্যাকাউন্ট (`{vrc_id}`) ইতিমধ্যে অন্য একজন Discord ব্যবহারকারীর সাথে যুক্ত রয়েছে।",
        "fetch_failed": "❌ VRChat প্রোফাইল ডেটা আনতে ব্যর্থ হয়েছে। অনুগ্রহ করে আপনার ইউজার আইডি যাচাই করুন অথবা পরে আবার চেষ্টা করুন।",
        "code_missing": "❌ আপনার VRChat বায়োতে যাচাইকরণ কোডটি **পাওয়া যায়নি**। নিশ্চিত করুন যে আপনি এটি সঠিকভাবে লিখেছেন।",
        "not_age_verified": "❌ আপনার VRChat অ্যাকাউন্টটি **বয়স যাচাইকৃত নয়**। অফিসিয়াল VRChat 18+ যাচাইকরণ আবশ্যক।",
        "verified": "✅ **যাচাইকরণ সম্পূর্ণ!**\n**{guild}**-এ আপনার বয়স যাচাই করা হয়েছে এবং সমস্ত উপযুক্ত O-SAVS সার্ভারের সাথে সিঙ্ক করা হয়েছে।\nএখন আপনি আপনার VRChat প্রোফাইল থেকে যাচাইকরণ কোডটি সরিয়ে ফেলতে পারেন।",
        "linked": "✅ **অ্যাকাউন্ট যুক্ত হয়েছে!**\nআপনার VRChat বয়স যাচাইকরণ বিশ্বব্যাপী রেকর্ড করা হয়েছে। আপনি যদি **{guild}**-এ রোল না পেয়ে থাকেন, তবে নিশ্চিত করুন যে আপনি প্রয়োজনীয় রোল পূর্বশর্তগুলো পূরণ করেছেন।",
        "required_role": "❌ এই সার্ভারে বয়স যাচাই করার আগে আপনার কাছে {role} রোলটি থাকতে হবে।",
        "maintenance": "⚠️ **রক্ষণাবেক্ষণ চলছে**\nO-SAVS বর্তমানে রক্ষণাবেক্ষণের অধীনে রয়েছে, তাই বয়স যাচাইকরণ সাময়িকভাবে অনুপলব্ধ।\nদয়া করে পরে আবার চেষ্টা করুন। আপডেটগুলো {support} সাপোর্ট সার্ভারে পোস্ট করা হয়।",
        "data_delete_prompt": "⚠️ **আপনার ডেটা মুছে ফেলবেন?**\nএটি আপনার O-SAVS যাচাইকরণ রেকর্ড স্থায়ীভাবে মুছে ফেলবে এবং **আমাদের শেয়ার করা প্রতিটি সার্ভার** থেকে আপনার যাচাইকৃত রোল সরিয়ে ফেলবে। আপনি আবার যাচাই না করা পর্যন্ত সেই সার্ভারগুলোতে বয়স-সীমাবদ্ধ চ্যানেলগুলোতে অ্যাক্সেস হারিয়ে ফেলবেন।\n\nএটি পূর্বাবস্থায় ফেরানো যাবে না, তবে আপনি যেকোনো সময় আবার যাচাই করতে পারেন।",
        "data_delete_servers": "**যে সার্ভারগুলো থেকে আপনার যাচাইকরণ সরিয়ে ফেলা হবে ({count}):**",
        "data_delete_more": "+ আরও {count}টি",
        "data_delete_ban_note": "বৈশ্বিক নিষেধাজ্ঞার রেকর্ডগুলো বলবৎ করার জন্য রাখা হয় এবং এই কমান্ড দ্বারা প্রভাবিত হয় না। গোপনীয়তা নীতি দেখুন।",
        "data_delete_confirm_button": "আমার ডেটা মুছে ফেলুন",
        "data_delete_cancel_button": "বাতিল করুন",
        "data_delete_none": "ℹ️ **মুছে ফেলার মতো কিছু নেই**\nআপনার অ্যাকাউন্টের জন্য O-SAVS-এর কোনো যাচাইকরণ রেকর্ড নেই।",
        "data_delete_none_banned": "ℹ️ **মুছে ফেলার মতো কিছু নেই**\nআপনার অ্যাকাউন্টের জন্য O-SAVS-এর কোনো যাচাইকরণ রেকর্ড নেই। বৈশ্বিক নিষেধাজ্ঞার রেকর্ডগুলো বলবৎ করার জন্য রাখা হয় এবং এই কমান্ড দিয়ে মুছে ফেলা যায় না। গোপনীয়তা নীতি দেখুন।",
        "data_delete_pending": "⚠️ **ইতিমধ্যে অপেক্ষমাণ**\nআপনার ইতিমধ্যে একটি মুছে ফেলার নিশ্চিতকরণ খোলা আছে। এর বোতামগুলো ব্যবহার করুন অথবা এটি মেয়াদ শেষ হওয়ার জন্য অপেক্ষা করুন।",
        "data_delete_cancelled": "✅ **বাতিল করা হয়েছে**\nকিছুই মুছে ফেলা হয়নি।",
        "data_delete_expired": "⚠️ **নিশ্চিতকরণের মেয়াদ শেষ**\nকিছুই মুছে ফেলা হয়নি। আপনি যদি এখনও আপনার ডেটা মুছে ফেলতে চান তবে কমান্ডটি আবার চালান।",
        "data_delete_working": "⏳ **আপনার ডেটা মুছে ফেলা হচ্ছে...**\nআপনি যদি আমার সাথে অনেক সার্ভার শেয়ার করেন তবে এতে কিছুটা সময় লাগতে পারে।",
        "data_delete_done": "✅ **ডেটা মুছে ফেলা হয়েছে**\nআপনার O-SAVS যাচাইকরণ রেকর্ড মুছে ফেলা হয়েছে, এবং **{removed}**টি সার্ভার থেকে আপনার যাচাইকৃত রোল সরিয়ে ফেলা হয়েছে।\nআপনি বয়স যাচাই করুন বোতাম দিয়ে যেকোনো সময় আবার যাচাই করতে পারেন।",
        "data_delete_done_partial": "⚠️ **ডেটা মুছে ফেলা হয়েছে, কিছু রোল রয়ে গেছে**\nআপনার O-SAVS যাচাইকরণ রেকর্ড মুছে ফেলা হয়েছে, এবং **{removed}**টি সার্ভার থেকে আপনার যাচাইকৃত রোল সরিয়ে ফেলা হয়েছে। আমি এটি সরাতে পারিনি: {servers}\nওই সার্ভারের স্টাফদের এটি সরিয়ে ফেলতে বলুন। আপনি বয়স যাচাই করুন বোতাম দিয়ে যেকোনো সময় আবার যাচাই করতে পারেন।",
        "data_delete_failed": "❌ **কিছু একটা ভুল হয়েছে**\nআপনার ডেটা মুছে ফেলা যায়নি এবং কিছু পরিবর্তন করা হয়নি। অনুগ্রহ করে আবার চেষ্টা করুন, অথবা {support} সাপোর্ট সার্ভারে আমাদের সাথে যোগাযোগ করুন।",
        "invalid_title": "অবৈধ ইনপুট!",
        "invalid_body": "কোনো বৈধ VRChat ইউজার আইডি সনাক্ত করা যায়নি。\nদয়া করে আপনার **প্রোফাইল লিঙ্ক** (যেমন `https://vrchat.com/home/user/usr_...`) অথবা কাঁচা **ইউজার আইডি** (`usr_...`) পেস্ট করুন。\nযদি আপনার বিশ্বাস হয় যে এটি একটি ত্রুটি, তবে আপনি {support} সাপোর্ট সার্ভারে সহায়তা পেতে পারেন。\n\nআপনি প্রবেশ করিয়েছেন: `{input}`",
    },
    "bg": {
        "banned_discord": "❌ Вашият Discord профил беше баннат от административния екип за O-SAVS.\nАко смятате, че този бан е издаден по погрешка, можете да обжалвате, като се присъедините към сървъра за поддръжка {support}.",
        "banned_vrchat": "❌ Вашият VRChat профил беше баннат от административния екип за O-SAVS.\nАко смятате, че този бан е издаден по погрешка, можете да обжалвате, като се присъедините към сървъра за поддръжка {support}.",
        "linked_discord": "❌ Вашият Discord профил вече е свързан с VRChat ID (`{vrc_id}`).\nАко трябва да премахнете връзката с този профил, можете да се присъедините към сървъра за поддръжка {support}.",
        "linked_vrchat": "❌ VRChat профилът (`{vrc_id}`) вече е свързан с друг потребител на Discord.",
        "fetch_failed": "❌ Неуспешно извличане на данните за VRChat профила. Моля, проверете своето потребителско ID или опитайте отново по-късно.",
        "code_missing": "❌ Кодът за потвърждение **не беше намерен** във вашата VRChat биография. Уверете се, че сте го въвели правилно.",
        "not_age_verified": "❌ Вашият VRChat профил **не е с потвърдена възраст**. Изисква се официално потвърждение за 18+ във VRChat.",
        "verified": "✅ **Потвърждението е завършено!**\nВашата възраст беше потвърдена в **{guild}** и синхронизирана с всички подходящи O-SAVS сървъри.\nВече можете да премахнете кода за потвърждение от вашия VRChat профил.",
        "linked": "✅ **Профилът е свързан!**\nПотвърждението на вашата възраст във VRChat е записано глобално. Ако не сте получили ролята в **{guild}**, уверете се, че отговаряте на всички изисквани предварителни условия за ролята.",
        "required_role": "❌ Трябва да имате ролята {role}, преди да можете да потвърдите възрастта си в този сървър.",
        "maintenance": "⚠️ **В процес на поддръжка**\nO-SAVS в момента е в процес на поддръжка, така че потвърждението на възрастта е временно недостъпно.\nМоля, опитайте отново по-късно. Актуализациите се публикуват в сървъра за поддръжка {support}.",
        "data_delete_prompt": "⚠️ **Изтриване на вашите данни?**\nТова ще изтрие за постоянно вашия запис за верификация в O-SAVS и ще премахне вашата потвърдена роля от **всеки сървър, който споделяме**. Ще загубите достъп до каналите с ограничение по възраст в тези сървъри, докато не се верифицирате отново.\n\nТова действие не може да бъде отменено, но можете да се верифицирате отново по всяко време.",
        "data_delete_servers": "**Сървъри, в които верификацията ви ще бъде премахната ({count}):**",
        "data_delete_more": "+още {count}",
        "data_delete_ban_note": "Записите за глобални банвания се пазят с цел тяхното прилагане и не се засягат от тази команда. Вижте Политиката за поверителност.",
        "data_delete_confirm_button": "Изтрий моите данни",
        "data_delete_cancel_button": "Отказ",
        "data_delete_none": "ℹ️ **Няма нищо за изтриване**\nO-SAVS няма запис за верификация за вашия профил.",
        "data_delete_none_banned": "ℹ️ **Няма нищо за изтриване**\nO-SAVS няма запис за верификация за вашия профил. Записите за глобални банвания се пазят с цел тяхното прилагане и не могат да бъдат изтрити с тази команда. Вижте Политиката за поверителност.",
        "data_delete_pending": "⚠️ **Вече е в очакване**\nВече имате отворено потвърждение за изтриване. Използвайте бутоните му или изчакайте да изтече.",
        "data_delete_cancelled": "✅ **Отказано**\nНищо не е изтрито.",
        "data_delete_expired": "⚠️ **Потвърждението е изтекло**\nНищо не е изтрито. Изпълнете командата отново, ако все още искате да изтриете данните си.",
        "data_delete_working": "⏳ **Изтриване на вашите данни...**\nТова може да отнеме малко време, ако споделяте много сървъри с мен.",
        "data_delete_done": "✅ **Данните са изтрити**\nВашият запис за верификация в O-SAVS беше изтрит, а потвърдената ви роля беше премахната в **{removed}** сървър(а).\nМожете да се верифицирате отново по всяко време с бутона Потвърди възрастта.",
        "data_delete_done_partial": "⚠️ **Данните са изтрити, някои роли остават**\nВашият запис за верификация в O-SAVS беше изтрит, а потвърдената ви роля беше премахната в **{removed}** сървър(а). Не успях да я премахна в: {servers}\nПомолете персонала на този сървър да я премахне. Можете да се верифицирате отново по всяко време с бутона Потвърди възрастта.",
        "data_delete_failed": "❌ **Нещо се обърка**\nДанните ви не можаха да бъдат изтрити и нищо не беше променено. Моля, опитайте отново или се свържете с нас в сървъра за поддръжка {support}.",
        "invalid_title": "Невалидни данни!",
        "invalid_body": "Не можа да бъде открито валидно VRChat потребителско ID.\nМоля, поставете **линк към профила си** (напр. `https://vrchat.com/home/user/usr_...`) или суровото **потребителско ID** (`usr_...`).\nАко смятате, че това е грешка, можете да получите помощ в сървъра за поддръжка {support}.\n\nВъведохте: `{input}`",
    },
    "ca": {
        "banned_discord": "❌ El teu compte de Discord ha estat banejat per l'equip d'administració d'O-SAVS.\nSi creus que aquest bandeig s'ha aplicat per error, pots apel·lar unint-te al servidor de suport {support}.",
        "banned_vrchat": "❌ El teu compte de VRChat ha estat banejat per l'equip d'administració d'O-SAVS.\nSi creus que aquest bandeig s'ha aplicat per error, pots apel·lar unint-te al servidor de suport {support}.",
        "linked_discord": "❌ El teu compte de Discord ja està vinculat a l'ID de VRChat (`{vrc_id}`).\nSi necessites desvincular aquest compte, pots unir-te al servidor de suport {support}.",
        "linked_vrchat": "❌ El compte de VRChat (`{vrc_id}`) ja està vinculat a un altre usuari de Discord.",
        "fetch_failed": "❌ No s'han pogut obtenir les dades del perfil de VRChat. Comprova el teu ID d'usuari o torna-ho a provar més tard.",
        "code_missing": "❌ El codi de verificació **no s'ha trobat** a la biografia del teu VRChat. Assegura't d'haver-lo escrit correctament.",
        "not_age_verified": "❌ El teu compte de VRChat **no té l'edat verificada**. Es requereix la verificació oficial de VRChat 18+.",
        "verified": "✅ **Verificació completada!**\nLa teva edat s'ha verificat a **{guild}** i s'ha sincronitzat amb tots els servidors d'O-SAVS elegibles.\nAra pots eliminar el codi de verificació del teu perfil de VRChat.",
        "linked": "✅ **Compte vinculat!**\nLa teva verificació d'edat de VRChat s'ha registrat globalment. Si no has rebut elrol a **{guild}**, assegura't de complir amb els requisits de rol necessaris.",
        "required_role": "❌ Has de tenir el rol {role} abans de poder verificar la teva edat en aquest servidor.",
        "maintenance": "⚠️ **En manteniment**\nO-SAVS està actualment en manteniment, així que la verificació d'edat no està disponible temporalment.\nTorna-ho a provar més tard. Les novetats es publiquen al servidor de suport {support}.",
        "data_delete_prompt": "⚠️ **Voles suprimir les teves dades?**\nAixò suprimirà permanentment el teu registre de verificació d'O-SAVS i eliminarà el teu rol de verificat de **tots els servidors que compartim**. Perdras l'accés als canals amb restricció d'edat en aquests servidors fins que et verifiquis de nou.\n\nAixò no es pot desfer, però pots tornar a verificar-te en qualsevol moment.",
        "data_delete_servers": "**Servidors on se't retirarà la verificació ({count}):**",
        "data_delete_more": "+{count} més",
        "data_delete_ban_note": "Els registres de bans globals es conserven per fer-los complir i no es veuen afectats per aquesta comanda. Consulta la Política de Privacitat.",
        "data_delete_confirm_button": "Suprimeix les meves dades",
        "data_delete_cancel_button": "Cancel·la",
        "data_delete_none": "ℹ️ **Res a suprimir**\nO-SAVS no té cap registre de verificació per al teu compte.",
        "data_delete_none_banned": "ℹ️ **Res a suprimir**\nO-SAVS no té cap registre de verificasjon per al teu compte. Els registres de bans globals es conserven per fer-los complir i no es poden suprimir amb aquesta comanda. Consulta la Política de Privacitat.",
        "data_delete_pending": "⚠️ **Ja hi ha una sol·licitud pendent**\nJa tens una confirmació de supressió oberta. Utilitza els seus botons o espera que expiri.",
        "data_delete_cancelled": "✅ **Cancel·lat**\nNo s'ha suprimit res.",
        "data_delete_expired": "⚠️ **La confirmació ha expirat**\nNo s'ha suprimit res. Torna a executar la comanda si encara vols suprimir les teves dades.",
        "data_delete_working": "⏳ **Suprimint les teves dades...**\nAixò pot trigar una mica si comparteixes molts servidors amb mi.",
        "data_delete_done": "✅ **Dades suprimides**\nEl teu registre de verificació d'O-SAVS s'ha suprimit i el teu rol de verificat s'ha eliminat a **{removed}** servidor(es).\nPots tornar a verificar-te en qualsevol moment amb el botó Verifica l'edat.",
        "data_delete_done_partial": "⚠️ **Dades suprimides, alguns rols es mantenen**\nEl teu registre de verificació d'O-SAVS s'ha suprimit i el teu rol de verificat s'ha eliminat a **{removed}** servidor(es). No he pogut eliminar-lo a: {servers}\nDemana al personal d'aquell servidor que l'elimini. Pots tornar a verificar-te en qualsevol moment amb el botó Verifica l'edat.",
        "data_delete_failed": "❌ **Alguna cosa ha anat malament**\nLes teves dades no s'han pogut suprimir i no s'ha modificat res. Torna-ho a provar o contacta amb nosaltres al servidor de suport {support}.",
        "invalid_title": "Entrada no vàlida!",
        "invalid_body": "No s'ha pogut detectar un ID d'usuari de VRChat vàlid.\nEnganxa l'**enllaç del teu perfil** (p. ex., `https://vrchat.com/home/user/usr_...`) o l'**ID d'usuari** (`usr_...`).\nSi creus que es tracta d'un error, pots obtenir ajuda al servidor de suport {support}.\n\nHas introduit: `{input}`",
    },
}

_GLOBAL_KEYS = ("name_global_bans", "name_global_sync", "verified_existing")

_GLOBAL_TEXT = {
    "en": ("Global Ban List", "Global Verification Sync", "✅ **Verification complete!**\nYou were already verified with O-SAVS, so you now have the role in **{guild}**."),
    "de": ("Globale Sperrliste", "Globale Verifizierungs-Synchronisierung", "✅ **Verifizierung abgeschlossen!**\nDu warst bereits bei O-SAVS verifiziert und hast nun die Rolle auf **{guild}**."),
    "es": ("Lista de bloqueo global", "Sincronización global de verificación", "✅ **¡Verificación completada!**\nYa estabas verificado en O-SAVS, así que ahora tienes el rol en **{guild}**."),
    "es-419": ("Lista de bloqueo global", "Sincronización global de verificación", "✅ **¡Verificación completada!**\nYa estabas verificado en O-SAVS, así que ahora tienes el rol en **{guild}**."),
    "it": ("Lista ban globale", "Sincronizzazione globale delle verifiche", "✅ **Verifica completata!**\nEri già verificato su O-SAVS, quindi ora hai il ruolo in **{guild}**."),
    "hu": ("Globális tiltólista", "Globális hitelesítés-szinkron", "✅ **Hitelesítés befejezve!**\nMár hitelesítve voltál az O-SAVS-ben, így megkaptad a rangot a(z) **{guild}** szerveren."),
    "nl": ("Globale banlijst", "Globale verificatiesynchronisatie", "✅ **Verificatie voltooid!**\nJe was al geverifieerd bij O-SAVS en hebt nu de rol op **{guild}**."),
    "pl": ("Globalna lista banów", "Globalna synchronizacja weryfikacji", "✅ **Weryfikacja zakończona!**\nMasz już weryfikację w O-SAVS, więc otrzymujesz rolę na serwerze **{guild}**."),
    "pt-BR": ("Lista global de banimentos", "Sincronização global de verificação", "✅ **Verificação concluída!**\nVocê já era verificado no O-SAVS e agora tem o cargo em **{guild}**."),
    "ro": ("Lista globală de interdicții", "Sincronizare globală a verificării", "✅ **Verificare finalizată!**\nErai deja verificat în O-SAVS, așa că acum ai rolul pe **{guild}**."),
    "sv": ("Global bannlista", "Global verifieringssynk", "✅ **Verifieringen är klar!**\nDu var redan verifierad hos O-SAVS och har nu rollen på **{guild}**."),
    "vi": ("Danh sách cấm toàn cầu", "Đồng bộ xác minh toàn cầu", "✅ **Xác minh hoàn tất!**\nBạn đã được xác minh với O-SAVS từ trước, nên giờ bạn có vai trò trong **{guild}**."),
    "tr": ("Küresel Yasak Listesi", "Küresel Doğrulama Eşitlemesi", "✅ **Doğrulama tamamlandı!**\nO-SAVS'ta zaten doğrulanmıştın, artık **{guild}** sunucusunda rolün var."),
    "cs": ("Globální seznam banů", "Globální synchronizace ověření", "✅ **Ověření dokončeno!**\nV O-SAVS už jsi ověřený, takže teď máš roli na serveru **{guild}**."),
    "ru": ("Глобальный список банов", "Глобальная синхронизация верификации", "✅ **Верификация завершена!**\nВы уже были верифицированы в O-SAVS и теперь получили роль на сервере **{guild}**."),
    "uk": ("Глобальний список банів", "Глобальна синхронізація верифікації", "✅ **Верифікацію завершено!**\nВи вже були верифіковані в O-SAVS і тепер маєте роль на сервері **{guild}**."),
    "th": ("รายชื่อแบนสากล", "ซิงค์การยืนยันสากล", "✅ **ยืนยันเสร็จสมบูรณ์!**\nคุณเคยยืนยันกับ O-SAVS แล้ว ตอนนี้จึงได้รับบทบาทใน **{guild}**"),
    "zh-CN": ("全局封禁名单", "全局验证同步", "✅ **验证完成！**\n你此前已通过 O-SAVS 验证，现已在 **{guild}** 获得身份组。"),
    "zh-TW": ("全域封鎖名單", "全域驗證同步", "✅ **驗證完成！**\n你先前已通過 O-SAVS 驗證，現已在 **{guild}** 獲得身分組。"),
    "ja": ("グローバルBANリスト", "グローバル認証同期", "✅ **認証が完了しました！**\nO-SAVS で認証済みのため、**{guild}** のロールが付与されました。"),
    "ko": ("전체 차단 목록", "전체 인증 동기화", "✅ **인증이 완료되었습니다!**\n이미 O-SAVS 인증을 받았으므로 **{guild}**의 역할이 지급되었습니다."),
    "fr": ("Liste de bannissement globale", "Synchronisation globale des vérifications", "✅ **Vérification terminée !**\nVous étiez déjà vérifié sur O-SAVS, vous avez donc maintenant le rôle sur **{guild}**."),
    "ar": ("قائمة الحظر العامة", "مزامنة التحقق العامة", "✅ **اكتمل التحقق!**\nلقد تم التحقق منك مسبقاً في O-SAVS، ولديك الآن الدور في **{guild}**."),
    "id": ("Daftar Ban Global", "Sinkronisasi Verifikasi Global", "✅ **Verifikasi selesai!**\nAnda sudah terverifikasi di O-SAVS, jadi sekarang Anda memiliki peran di **{guild}**."),
    "pt-PT": ("Lista global de banimentos", "Sincronização global de verificação", "✅ **Verificação concluída!**\nJá estava verificado no O-SAVS e tem agora o cargo em **{guild}**."),
    "fil": ("Global na Listahan ng Ban", "Global na Pag-sync ng Verification", "✅ **Kumpleto na ang verification!**\nVerified ka na sa O-SAVS, kaya mayroon ka na ng role sa **{guild}**."),
    "he": ("רשימת חסימות גלובלית", "סנכרון אימות גלובלי", "✅ **האימות הושלם!**\nכבר אומתת ב-O-SAVS, ולכן יש לך כעת את התפקיד ב-**{guild}**."),
    "fi": ("Maailmanlaajuinen porttikieltolista", "Maailmanlaajuinen verifiointisynkronointi", "✅ **Vahvistus valmis!**\nOlit jo vahvistettu O-SAVSissa, joten sinulla on nyt rooli palvelimella **{guild}**."),
    "ms": ("Senarai Sekatan Global", "Penyegerakan Pengesahan Global", "✅ **Pengesahan selesai!**\nAnda sudah disahkan dengan O-SAVS, jadi kini anda mempunyai peranan dalam **{guild}**."),
    "sk": ("Globálny zoznam banov", "Globálna synchronizácia overenia", "✅ **Overenie dokončené!**\nV O-SAVS už si overený, takže teraz máš rolu na serveri **{guild}**."),
    "hi": ("वैश्विक प्रतिबंध सूची", "वैश्विक सत्यापन सिंक", "✅ **सत्यापन पूर्ण!**\nआप O-SAVS पर पहले से सत्यापित थे, इसलिए अब आपके पास **{guild}** में भूमिका है।"),
    "el": ("Καθολική λίστα αποκλεισμών", "Καθολικός συγχρονισμός επαλήθευσης", "✅ **Η επαλήθευση ολοκληρώθηκε!**\nΕίχατε ήδη επαληθευτεί στο O-SAVS, οπότε τώρα έχετε τον ρόλο στο **{guild}**."),
    "da": ("Global banliste", "Global verifikationssynkronisering", "✅ **Verifikation fuldført!**\nDu var allerede verificeret hos O-SAVS og har nu rollen i **{guild}**."),
    "nb": ("Global utestengelsesliste", "Global verifiseringssynk", "✅ **Verifisering fullført!**\nDu var allerede verifisert hos O-SAVS og har nå rollen på **{guild}**."),
    "fa": ("فهرست مسدودی سراسری", "همگام‌سازی سراسری تأیید", "✅ **تأیید کامل شد!**\nشما قبلاً در O-SAVS تأیید شده بودید و اکنون نقش را در **{guild}** دارید."),
    "sr": ("Глобална листа забрана", "Глобална синхронизација верификације", "✅ **Верификација завршена!**\nВећ сте верификовани на O-SAVS-у, па сада имате улогу у **{guild}**."),
    "hr": ("Globalni popis zabrana", "Globalna sinkronizacija potvrda", "✅ **Potvrđivanje završeno!**\nVeć ste potvrđeni na O-SAVS-u pa sada imate ulogu na **{guild}**."),
    "bn": ("বৈশ্বিক নিষেধাজ্ঞা তালিকা", "বৈশ্বিক যাচাইকরণ সিঙ্ক", "✅ **যাচাইকরণ সম্পূর্ণ!**\nআপনি আগেই O-SAVS-এ যাচাইকৃত, তাই এখন **{guild}**-এ আপনার রোল আছে।"),
    "bg": ("Глобален списък със забрани", "Глобална синхронизация на потвържденията", "✅ **Потвърждението е завършено!**\nВече бяхте потвърдени в O-SAVS и сега имате ролята в **{guild}**."),
    "ca": ("Llista global de bloqueigs", "Sincronització global de verificació", "✅ **Verificació completada!**\nJa estaves verificat a O-SAVS, així que ara tens el rol a **{guild}**."),
}

for _code, _row in _GLOBAL_TEXT.items():
    _MESSAGES[_code].update(zip(_GLOBAL_KEYS, _row))

_WHATS_THIS = {
    "en": dict(
        btn_whats_this="What's this?",
        help_global_bans=(
            "The global ban list is a shared list of Discord and VRChat accounts that O-SAVS Administrators have banned.\n\n"
            "**On:** banned users can't verify in this server or get the verified role. Finishing setup also removes the role from banned users who already have it.\n\n"
            "**Off:** banned users can verify here like anyone else, and your verification logs show a ⚠️ Caution notice for them."
        ),
        help_global_sync=(
            "O-SAVS keeps a global database of verified users, so people only have to verify once.\n\n"
            "**On:** already verified members get the role automatically, for example when you finish setup or when they join.\n\n"
            "**Off:** they press the verify button in your server to get the role. They don't need a new code.\n\n"
            "If you set a required pre-verification role, members need it first."
        ),
    ),
    "de": dict(
        btn_whats_this="Was ist das?",
        help_global_bans=(
            "Die globale Sperrliste ist eine gemeinsame Liste von Discord- und VRChat-Konten, die von O-SAVS-Administratoren gesperrt wurden.\n\n"
            "**An:** Gesperrte Nutzer können sich auf diesem Server nicht verifizieren und erhalten die Verifiziert-Rolle nicht. Beim Abschließen der Einrichtung wird die Rolle außerdem gesperrten Nutzern entzogen, die sie bereits haben.\n\n"
            "**Aus:** Gesperrte Nutzer können sich hier wie alle anderen verifizieren, und deine Verifizierungsprotokolle zeigen für sie einen ⚠️ Achtung-Hinweis an."
        ),
        help_global_sync=(
            "O-SAVS führt eine globale Datenbank verifizierter Nutzer, damit man sich nur einmal verifizieren muss.\n\n"
            "**An:** Bereits verifizierte Mitglieder erhalten die Rolle automatisch, zum Beispiel wenn du die Einrichtung abschließt oder wenn sie beitreten.\n\n"
            "**Aus:** Sie klicken auf deinem Server auf den Verifizierungs-Button, um die Rolle zu erhalten. Einen neuen Code brauchen sie dafür nicht.\n\n"
            "Wenn du eine erforderliche Vorverifizierungs-Rolle festgelegt hast, benötigen Mitglieder zuerst diese."
        ),
    ),
    "es": dict(
        btn_whats_this="¿Qué es esto?",
        help_global_bans=(
            "La lista de bloqueo global es una lista compartida de cuentas de Discord y VRChat que los administradores de O-SAVS han bloqueado.\n\n"
            "**Activado:** los usuarios bloqueados no pueden verificarse en este servidor ni obtener el rol de verificado. Al terminar la configuración, también se quita el rol a los usuarios bloqueados que ya lo tengan.\n\n"
            "**Desactivado:** los usuarios bloqueados pueden verificarse aquí como cualquier otro, y tus registros de verificación muestran un aviso de ⚠️ Precaución para ellos."
        ),
        help_global_sync=(
            "O-SAVS mantiene una base de datos global de usuarios verificados, así que solo hace falta verificarse una vez.\n\n"
            "**Activado:** los miembros ya verificados reciben el rol automáticamente, por ejemplo cuando terminas la configuración o cuando se unen.\n\n"
            "**Desactivado:** pulsan el botón de verificar en tu servidor para obtener el rol. No necesitan un código nuevo.\n\n"
            "Si configuras un rol previo de verificación obligatorio, los miembros lo necesitan primero."
        ),
    ),
    "es-419": dict(
        btn_whats_this="¿Qué es esto?",
        help_global_bans=(
            "La lista de bloqueo global es una lista compartida de cuentas de Discord y VRChat que los administradores de O-SAVS han bloqueado.\n\n"
            "**Activado:** los usuarios bloqueados no pueden verificarse en este servidor ni obtener el rol de verificado. Al terminar la configuración, también se quita el rol a los usuarios bloqueados que ya lo tengan.\n\n"
            "**Desactivado:** los usuarios bloqueados pueden verificarse aquí como cualquier otra persona, y tus registros de verificación les muestran un aviso de ⚠️ Precaución."
        ),
        help_global_sync=(
            "O-SAVS mantiene una base de datos global de usuarios verificados, para que las personas solo tengan que verificarse una vez.\n\n"
            "**Activado:** los miembros ya verificados reciben el rol automáticamente, por ejemplo cuando terminas la configuración o cuando se unen.\n\n"
            "**Desactivado:** deben hacer clic en el botón de verificar en tu servidor para obtener el rol. No necesitan un código nuevo.\n\n"
            "Si configuras un rol previo a la verificación como requisito, los miembros lo necesitan primero."
        ),
    ),
    "it": dict(
        btn_whats_this="Cos'è?",
        help_global_bans=(
            "La lista ban globale è un elenco condiviso di account Discord e VRChat che gli amministratori di O-SAVS hanno bannato.\n\n"
            "**Attivo:** gli utenti bannati non possono verificarsi in questo server né ottenere il ruolo di verificato. Al termine della configurazione il ruolo viene rimosso anche agli utenti bannati che lo hanno già.\n\n"
            "**Disattivo:** gli utenti bannati possono verificarsi qui come chiunque altro, e i tuoi log di verifica mostrano per loro un avviso ⚠️ Attenzione."
        ),
        help_global_sync=(
            "O-SAVS mantiene un database globale degli utenti verificati, così basta verificarsi una sola volta.\n\n"
            "**Attivo:** i membri già verificati ricevono il ruolo automaticamente, ad esempio quando termini la configurazione o quando entrano nel server.\n\n"
            "**Disattivo:** premono il pulsante di verifica nel tuo server per ottenere il ruolo. Non serve un nuovo codice.\n\n"
            "Se imposti un ruolo di pre-verifica obbligatorio, i membri devono averlo prima."
        ),
    ),
    "hu": dict(
        btn_whats_this="Mi ez?",
        help_global_bans=(
            "A globális tiltólista a Discord- és VRChat-fiókok közös listája, amelyeket az O-SAVS adminisztrátorai kitiltottak.\n\n"
            "**Be:** a kitiltott felhasználók nem tudják magukat hitelesíteni ezen a szerveren, és nem kapják meg a hitelesített rangot. A beállítás befejezésekor azoktól a kitiltott felhasználóktól is elvesszük a rangot, akik már rendelkeznek vele.\n\n"
            "**Ki:** a kitiltott felhasználók itt is hitelesíthetik magukat, mint bárki más, a hitelesítési naplóidban pedig ⚠️ Figyelem értesítés jelenik meg róluk."
        ),
        help_global_sync=(
            "Az O-SAVS globális adatbázist vezet a hitelesített felhasználókról, így elég csak egyszer hitelesíteni magad.\n\n"
            "**Be:** a már hitelesített tagok automatikusan megkapják a rangot, például amikor befejezed a beállítást, vagy amikor csatlakoznak.\n\n"
            "**Ki:** a szerveredben a hitelesítés gombra kell kattintaniuk a rang megszerzéséhez. Új kódra nincs szükségük.\n\n"
            "Ha beállítottál kötelező hitelesítés előtti rangot, a tagoknak először arra van szükségük."
        ),
    ),
    "nl": dict(
        btn_whats_this="Wat is dit?",
        help_global_bans=(
            "De globale banlijst is een gedeelde lijst van Discord- en VRChat-accounts die door O-SAVS-beheerders zijn verbannen.\n\n"
            "**Aan:** verbannen gebruikers kunnen zich niet verifiëren op deze server en krijgen de geverifieerde rol niet. Bij het afronden van de installatie wordt de rol ook weggehaald bij verbannen gebruikers die hem al hebben.\n\n"
            "**Uit:** verbannen gebruikers kunnen zich hier net als iedereen verifiëren, en in je verificatielogboeken zie je voor hen een ⚠️ Let op-melding."
        ),
        help_global_sync=(
            "O-SAVS houdt een globale database van geverifieerde gebruikers bij, zodat mensen zich maar één keer hoeven te verifiëren.\n\n"
            "**Aan:** al geverifieerde leden krijgen de rol automatisch, bijvoorbeeld wanneer je de installatie afrondt of wanneer ze lid worden.\n\n"
            "**Uit:** ze drukken op de verificatieknop in je server om de rol te krijgen. Ze hebben geen nieuwe code nodig.\n\n"
            "Als je een vereiste rol vóór verificatie hebt ingesteld, hebben leden die eerst nodig."
        ),
    ),
    "pl": dict(
        btn_whats_this="Co to jest?",
        help_global_bans=(
            "Globalna lista banów to wspólna lista kont Discord i VRChat, które zostały zbanowane przez administratorów O-SAVS.\n\n"
            "**Włączone:** zbanowani użytkownicy nie mogą się zweryfikować na tym serwerze ani otrzymać roli zweryfikowanego. Zakończenie konfiguracji zabiera też tę rolę zbanowanym użytkownikom, którzy już ją mają.\n\n"
            "**Wyłączone:** zbanowani użytkownicy mogą się tu zweryfikować jak każdy inny, a w twoich logach weryfikacji pojawia się dla nich powiadomienie ⚠️ Uwaga."
        ),
        help_global_sync=(
            "O-SAVS prowadzi globalną bazę zweryfikowanych użytkowników, dzięki czemu wystarczy zweryfikować się tylko raz.\n\n"
            "**Włączone:** zweryfikowani już członkowie dostają rolę automatycznie, na przykład po zakończeniu konfiguracji albo gdy dołączą do serwera.\n\n"
            "**Wyłączone:** muszą kliknąć przycisk weryfikacji na twoim serwerze, aby otrzymać rolę. Nie potrzebują nowego kodu.\n\n"
            "Jeśli ustawisz wymaganą rolę przed weryfikacją, członkowie muszą ją mieć w pierwszej kolejności."
        ),
    ),
    "pt-BR": dict(
        btn_whats_this="O que é isso?",
        help_global_bans=(
            "A lista global de banimentos é uma lista compartilhada de contas do Discord e do VRChat que os administradores do O-SAVS baniram.\n\n"
            "**Ativado:** usuários banidos não podem se verificar neste servidor nem receber o cargo de verificado. Ao concluir a configuração, o cargo também é removido de usuários banidos que já o tenham.\n\n"
            "**Desativado:** usuários banidos podem se verificar aqui como qualquer outra pessoa, e seus registros de verificação mostram um aviso de ⚠️ Cuidado para eles."
        ),
        help_global_sync=(
            "O O-SAVS mantém um banco de dados global de usuários verificados, então as pessoas só precisam se verificar uma vez.\n\n"
            "**Ativado:** membros já verificados recebem o cargo automaticamente, por exemplo quando você conclui a configuração ou quando eles entram.\n\n"
            "**Desativado:** eles clicam no botão de verificação no seu servidor para receber o cargo. Não precisam de um novo código.\n\n"
            "Se você definir um cargo obrigatório de pré-verificação, os membros precisam dele primeiro."
        ),
    ),
    "ro": dict(
        btn_whats_this="Ce este asta?",
        help_global_bans=(
            "Lista globală de interdicții este o listă comună de conturi Discord și VRChat cărora administratorii O-SAVS le-au interzis accesul.\n\n"
            "**Activat:** utilizatorii cu interdicție nu se pot verifica pe acest server și nu primesc rolul de verificat. La finalizarea configurării, rolul este retras și utilizatorilor cu interdicție care îl au deja.\n\n"
            "**Dezactivat:** utilizatorii cu interdicție se pot verifica aici ca oricine altcineva, iar jurnalele tale de verificare afișează pentru ei o notificare ⚠️ Atenție."
        ),
        help_global_sync=(
            "O-SAVS păstrează o bază de date globală cu utilizatorii verificați, astfel încât oamenii trebuie să se verifice o singură dată.\n\n"
            "**Activat:** membrii deja verificați primesc rolul automat, de exemplu când finalizezi configurarea sau când se alătură.\n\n"
            "**Dezactivat:** ei apasă butonul de verificare de pe serverul tău ca să primească rolul. Nu au nevoie de un cod nou.\n\n"
            "Dacă setezi un rol obligatoriu de preverificare, membrii au nevoie mai întâi de el."
        ),
    ),
    "sv": dict(
        btn_whats_this="Vad är det här?",
        help_global_bans=(
            "Den globala bannlistan är en gemensam lista över Discord- och VRChat-konton som O-SAVS-administratörer har bannlyst.\n\n"
            "**På:** bannade användare kan inte verifiera sig på den här servern eller få den verifierade rollen. När du slutför konfigurationen tas rollen också bort från bannade användare som redan har den.\n\n"
            "**Av:** bannade användare kan verifiera sig här som alla andra, och dina verifieringsloggar visar en ⚠️ Varning om dem."
        ),
        help_global_sync=(
            "O-SAVS har en global databas över verifierade användare, så man behöver bara verifiera sig en gång.\n\n"
            "**På:** redan verifierade medlemmar får rollen automatiskt, till exempel när du slutför konfigurationen eller när de ansluter.\n\n"
            "**Av:** de trycker på verifieringsknappen på din server för att få rollen. De behöver ingen ny kod.\n\n"
            "Om du har ställt in en obligatorisk roll före verifiering måste medlemmarna ha den först."
        ),
    ),
    "vi": dict(
        btn_whats_this="Đây là gì?",
        help_global_bans=(
            "Danh sách cấm toàn cầu là danh sách dùng chung gồm các tài khoản Discord và VRChat đã bị quản trị viên O-SAVS cấm.\n\n"
            "**Bật:** người dùng bị cấm không thể xác minh trong máy chủ này và không nhận được vai trò đã xác minh. Khi hoàn tất thiết lập, vai trò cũng sẽ bị gỡ khỏi những người dùng bị cấm đang có vai trò đó.\n\n"
            "**Tắt:** người dùng bị cấm có thể xác minh ở đây như bao người khác, và nhật ký xác minh của bạn sẽ hiện thông báo ⚠️ Cảnh báo cho họ."
        ),
        help_global_sync=(
            "O-SAVS lưu một cơ sở dữ liệu toàn cầu về người dùng đã xác minh, nên mọi người chỉ cần xác minh một lần.\n\n"
            "**Bật:** thành viên đã xác minh sẽ tự động nhận vai trò, ví dụ khi bạn hoàn tất thiết lập hoặc khi họ tham gia.\n\n"
            "**Tắt:** họ nhấn nút xác minh trong máy chủ của bạn để nhận vai trò. Họ không cần mã mới.\n\n"
            "Nếu bạn đặt vai trò tiền xác minh bắt buộc, thành viên cần có vai trò đó trước."
        ),
    ),
    "tr": dict(
        btn_whats_this="Bu nedir?",
        help_global_bans=(
            "Küresel yasak listesi, O-SAVS yöneticilerinin yasakladığı Discord ve VRChat hesaplarının ortak listesidir.\n\n"
            "**Açık:** yasaklı kullanıcılar bu sunucuda doğrulanamaz ve doğrulanmış rolünü alamaz. Kurulumu bitirmek, rolü zaten olan yasaklı kullanıcılardan da rolü kaldırır.\n\n"
            "**Kapalı:** yasaklı kullanıcılar burada herkes gibi doğrulanabilir ve doğrulama günlüklerinde onlar için ⚠️ Dikkat bildirimi görünür."
        ),
        help_global_sync=(
            "O-SAVS, doğrulanmış kullanıcıların küresel bir veritabanını tutar; böylece kişilerin yalnızca bir kez doğrulanması yeterli olur.\n\n"
            "**Açık:** zaten doğrulanmış üyeler, örneğin kurulumu bitirdiğinde ya da sunucuya katıldıklarında rolü otomatik olarak alır.\n\n"
            "**Kapalı:** rolü almak için sunucunda doğrulama düğmesine basarlar. Yeni bir koda ihtiyaç duymazlar.\n\n"
            "Zorunlu bir doğrulama öncesi rolü belirlediysen, üyelerin önce o role sahip olması gerekir."
        ),
    ),
    "cs": dict(
        btn_whats_this="Co to je?",
        help_global_bans=(
            "Globální seznam banů je sdílený seznam účtů Discord a VRChat, které správci O-SAVS zabanovali.\n\n"
            "**Zapnuto:** zabanovaní uživatelé se na tomto serveru nemohou ověřit ani získat roli ověřeného. Dokončení nastavení také odebere roli zabanovaným uživatelům, kteří ji už mají.\n\n"
            "**Vypnuto:** zabanovaní uživatelé se tu mohou ověřit jako kdokoli jiný a v tvých protokolech ověření se u nich zobrazí upozornění ⚠️ Pozor."
        ),
        help_global_sync=(
            "O-SAVS vede globální databázi ověřených uživatelů, takže se lidé musí ověřit jen jednou.\n\n"
            "**Zapnuto:** už ověření členové dostanou roli automaticky, například když dokončíš nastavení nebo když se připojí.\n\n"
            "**Vypnuto:** pro získání role stisknou na tvém serveru tlačítko ověření. Nový kód nepotřebují.\n\n"
            "Pokud nastavíš povinnou roli před ověřením, členové ji musí mít jako první."
        ),
    ),
    "ru": dict(
        btn_whats_this="Что это?",
        help_global_bans=(
            "Глобальный список банов — это общий список аккаунтов Discord и VRChat, забаненных администраторами O-SAVS.\n\n"
            "**Включено:** забаненные пользователи не могут пройти верификацию на этом сервере и получить роль верифицированного. При завершении настройки роль также снимается у забаненных пользователей, у которых она уже есть.\n\n"
            "**Выключено:** забаненные пользователи могут пройти верификацию здесь, как и все остальные, а в ваших журналах верификации для них будет показано уведомление ⚠️ Внимание."
        ),
        help_global_sync=(
            "O-SAVS ведёт глобальную базу верифицированных пользователей, поэтому проходить верификацию нужно только один раз.\n\n"
            "**Включено:** уже верифицированные участники получают роль автоматически, например при завершении настройки или при входе на сервер.\n\n"
            "**Выключено:** чтобы получить роль, они нажимают кнопку верификации на вашем сервере. Новый код им не нужен.\n\n"
            "Если вы задали обязательную роль для предварительной верификации, участникам сначала нужна она."
        ),
    ),
    "uk": dict(
        btn_whats_this="Що це?",
        help_global_bans=(
            "Глобальний список банів — це спільний список акаунтів Discord і VRChat, забанених адміністраторами O-SAVS.\n\n"
            "**Увімкнено:** забанені користувачі не можуть пройти верифікацію на цьому сервері й отримати роль верифікованого. Під час завершення налаштування роль також знімається в забанених користувачів, які вже її мають.\n\n"
            "**Вимкнено:** забанені користувачі можуть пройти верифікацію тут, як і всі інші, а у ваших журналах верифікації для них показується сповіщення ⚠️ Увага."
        ),
        help_global_sync=(
            "O-SAVS веде глобальну базу верифікованих користувачів, тож проходити верифікацію потрібно лише один раз.\n\n"
            "**Увімкнено:** уже верифіковані учасники отримують роль автоматично, наприклад під час завершення налаштування або коли приєднуються до сервера.\n\n"
            "**Вимкнено:** щоб отримати роль, вони натискають кнопку верифікації на вашому сервері. Новий код їм не потрібен.\n\n"
            "Якщо ви встановили обов'язкову роль для попередньої верифікації, учасникам спочатку потрібна вона."
        ),
    ),
    "th": dict(
        btn_whats_this="นี่คืออะไร?",
        help_global_bans=(
            "รายชื่อแบนสากลคือรายชื่อบัญชี Discord และ VRChat ที่ผู้ดูแล O-SAVS แบนไว้ และใช้ร่วมกัน\n\n"
            "**เปิด:** ผู้ใช้ที่ถูกแบนจะยืนยันตัวตนในเซิร์ฟเวอร์นี้ไม่ได้และจะไม่ได้รับบทบาทที่ยืนยันแล้ว การตั้งค่าให้เสร็จสิ้นจะถอดบทบาทออกจากผู้ใช้ที่ถูกแบนซึ่งมีบทบาทนี้อยู่แล้วด้วย\n\n"
            "**ปิด:** ผู้ใช้ที่ถูกแบนสามารถยืนยันที่นี่ได้เหมือนคนอื่น ๆ และบันทึกการยืนยันของคุณจะแสดงการแจ้งเตือน ⚠️ ข้อควรระวัง สำหรับผู้ใช้เหล่านั้น"
        ),
        help_global_sync=(
            "O-SAVS เก็บฐานข้อมูลสากลของผู้ใช้ที่ยืนยันแล้ว ผู้ใช้จึงยืนยันเพียงครั้งเดียวก็พอ\n\n"
            "**เปิด:** สมาชิกที่ยืนยันแล้วจะได้รับบทบาทโดยอัตโนมัติ เช่น เมื่อคุณตั้งค่าเสร็จหรือเมื่อพวกเขาเข้าร่วม\n\n"
            "**ปิด:** สมาชิกต้องกดปุ่มยืนยันในเซิร์ฟเวอร์ของคุณเพื่อรับบทบาท โดยไม่ต้องใช้โค้ดใหม่\n\n"
            "หากคุณกำหนดบทบาทก่อนยืนยันที่จำเป็น สมาชิกต้องมีบทบาทนั้นก่อน"
        ),
    ),
    "zh-CN": dict(
        btn_whats_this="这是什么？",
        help_global_bans=(
            "全局封禁名单是由 O-SAVS 管理员封禁的 Discord 和 VRChat 账号的共享名单。\n\n"
            "**开启：**被封禁的用户无法在此服务器验证，也无法获得已验证身份组。完成设置时，还会从已拥有该身份组的被封禁用户身上移除它。\n\n"
            "**关闭：**被封禁的用户可以像其他人一样在这里验证，你的验证日志会为他们显示 ⚠️ 注意 提示。"
        ),
        help_global_sync=(
            "O-SAVS 维护着一个已验证用户的全局数据库，因此用户只需验证一次。\n\n"
            "**开启：**已验证的成员会自动获得身份组，例如在你完成设置时或他们加入时。\n\n"
            "**关闭：**他们需要在你的服务器中点击验证按钮来获得身份组，不需要新的验证码。\n\n"
            "如果你设置了必需的验证前身份组，成员需要先拥有它。"
        ),
    ),
    "zh-TW": dict(
        btn_whats_this="這是什麼？",
        help_global_bans=(
            "全域封鎖名單是由 O-SAVS 管理員封鎖的 Discord 與 VRChat 帳號的共用名單。\n\n"
            "**開啟：**被封鎖的使用者無法在此伺服器驗證，也無法取得已驗證身分組。完成設定時，也會從已擁有該身分組的被封鎖使用者身上移除。\n\n"
            "**關閉：**被封鎖的使用者可以像其他人一樣在此驗證，你的驗證紀錄會為他們顯示 ⚠️ 注意 通知。"
        ),
        help_global_sync=(
            "O-SAVS 維護著一個已驗證使用者的全域資料庫，因此使用者只需驗證一次。\n\n"
            "**開啟：**已驗證的成員會自動取得身分組，例如在你完成設定時或他們加入時。\n\n"
            "**關閉：**他們需要在你的伺服器中點擊驗證按鈕來取得身分組，不需要新的驗證碼。\n\n"
            "如果你設定了必要的驗證前身分組，成員需要先擁有它。"
        ),
    ),
    "ja": dict(
        btn_whats_this="これは何？",
        help_global_bans=(
            "グローバルBANリストは、O-SAVS の管理者がBANした Discord と VRChat のアカウントの共有リストです。\n\n"
            "**オン：**BANされたユーザーはこのサーバーで認証できず、認証済みロールも受け取れません。セットアップを完了すると、すでにロールを持っているBAN済みユーザーからもロールが削除されます。\n\n"
            "**オフ：**BANされたユーザーも他のユーザーと同じようにここで認証でき、認証ログにはそのユーザーについて ⚠️ 注意 の通知が表示されます。"
        ),
        help_global_sync=(
            "O-SAVS は認証済みユーザーのグローバルデータベースを保持しているため、認証は一度だけで済みます。\n\n"
            "**オン：**認証済みのメンバーは、たとえばセットアップの完了時や参加時に、自動的にロールを受け取ります。\n\n"
            "**オフ：**メンバーはサーバー内の認証ボタンを押してロールを受け取ります。新しいコードは必要ありません。\n\n"
            "必須の事前認証ロールを設定している場合、メンバーは先にそのロールが必要です。"
        ),
    ),
    "ko": dict(
        btn_whats_this="이게 뭔가요?",
        help_global_bans=(
            "전체 차단 목록은 O-SAVS 관리자가 차단한 Discord 및 VRChat 계정의 공유 목록입니다.\n\n"
            "**켜짐:** 차단된 사용자는 이 서버에서 인증할 수 없고 인증 완료 역할도 받을 수 없습니다. 설정을 완료하면 이미 역할을 가진 차단된 사용자에게서도 역할이 제거됩니다.\n\n"
            "**꺼짐:** 차단된 사용자도 다른 사람처럼 이곳에서 인증할 수 있으며, 인증 로그에는 해당 사용자에 대한 ⚠️ 주의 알림이 표시됩니다."
        ),
        help_global_sync=(
            "O-SAVS는 인증된 사용자의 전체 데이터베이스를 유지하므로 한 번만 인증하면 됩니다.\n\n"
            "**켜짐:** 이미 인증된 멤버는 설정을 완료할 때나 서버에 참가할 때 등에 역할을 자동으로 받습니다.\n\n"
            "**꺼짐:** 멤버가 서버에서 인증 버튼을 눌러 역할을 받아야 합니다. 새 코드는 필요하지 않습니다.\n\n"
            "필수 사전 인증 역할을 설정했다면 멤버는 해당 역할이 먼저 있어야 합니다."
        ),
    ),
    "fr": dict(
        btn_whats_this="C'est quoi ?",
        help_global_bans=(
            "La liste de bannissement globale est une liste partagée de comptes Discord et VRChat que les administrateurs d'O-SAVS ont bannis.\n\n"
            "**Activé :** les utilisateurs bannis ne peuvent pas se vérifier sur ce serveur ni obtenir le rôle de vérifié. La fin de la configuration retire aussi le rôle aux utilisateurs bannis qui l'ont déjà.\n\n"
            "**Désactivé :** les utilisateurs bannis peuvent se vérifier ici comme n'importe qui, et vos journaux de vérification affichent pour eux un avis ⚠️ Attention."
        ),
        help_global_sync=(
            "O-SAVS tient une base de données globale des utilisateurs vérifiés, afin que chacun n'ait à se vérifier qu'une seule fois.\n\n"
            "**Activé :** les membres déjà vérifiés reçoivent le rôle automatiquement, par exemple lorsque vous terminez la configuration ou lorsqu'ils rejoignent le serveur.\n\n"
            "**Désactivé :** ils appuient sur le bouton de vérification de votre serveur pour obtenir le rôle. Ils n'ont pas besoin d'un nouveau code.\n\n"
            "Si vous avez défini un rôle de pré-vérification obligatoire, les membres doivent d'abord l'avoir."
        ),
    ),
    "ar": dict(
        btn_whats_this="ما هذا؟",
        help_global_bans=(
            "قائمة الحظر العامة هي قائمة مشتركة بحسابات Discord وVRChat التي حظرها مسؤولو O-SAVS.\n\n"
            "**مفعّل:** لا يمكن للمستخدمين المحظورين التحقق في هذا الخادم ولا الحصول على دور التحقق. كما يؤدي إنهاء الإعداد إلى إزالة الدور من المستخدمين المحظورين الذين يملكونه بالفعل.\n\n"
            "**معطّل:** يمكن للمستخدمين المحظورين التحقق هنا مثل أي شخص آخر، وتعرض سجلات التحقق لديك إشعار ⚠️ تنبيه بشأنهم."
        ),
        help_global_sync=(
            "يحتفظ O-SAVS بقاعدة بيانات عامة للمستخدمين الذين تم التحقق منهم، لذلك يكفي أن يتحقق الأشخاص مرة واحدة فقط.\n\n"
            "**مفعّل:** يحصل الأعضاء الذين تم التحقق منهم مسبقاً على الدور تلقائياً، مثلاً عند إنهاء الإعداد أو عند انضمامهم.\n\n"
            "**معطّل:** يضغطون على زر التحقق في خادمك للحصول على الدور. ولا يحتاجون إلى رمز جديد.\n\n"
            "إذا حدّدت دوراً مطلوباً قبل التحقق، فيحتاج الأعضاء إليه أولاً."
        ),
    ),
    "id": dict(
        btn_whats_this="Apa ini?",
        help_global_bans=(
            "Daftar ban global adalah daftar bersama akun Discord dan VRChat yang telah diban oleh Administrator O-SAVS.\n\n"
            "**Aktif:** pengguna yang diban tidak dapat memverifikasi diri di server ini maupun mendapatkan peran terverifikasi. Menyelesaikan penyiapan juga mencabut peran dari pengguna yang diban dan sudah memilikinya.\n\n"
            "**Nonaktif:** pengguna yang diban dapat memverifikasi diri di sini seperti pengguna lain, dan log verifikasi Anda menampilkan pemberitahuan ⚠️ Perhatian untuk mereka."
        ),
        help_global_sync=(
            "O-SAVS menyimpan basis data global pengguna terverifikasi, sehingga orang hanya perlu verifikasi satu kali.\n\n"
            "**Aktif:** anggota yang sudah terverifikasi mendapat peran secara otomatis, misalnya saat Anda menyelesaikan penyiapan atau saat mereka bergabung.\n\n"
            "**Nonaktif:** mereka menekan tombol verifikasi di server Anda untuk mendapatkan peran. Mereka tidak memerlukan kode baru.\n\n"
            "Jika Anda menetapkan peran pra-verifikasi wajib, anggota memerlukannya terlebih dahulu."
        ),
    ),
    "pt-PT": dict(
        btn_whats_this="O que é isto?",
        help_global_bans=(
            "A lista global de banimentos é uma lista partilhada de contas do Discord e do VRChat que os administradores do O-SAVS baniram.\n\n"
            "**Ativado:** os utilizadores banidos não podem verificar-se neste servidor nem obter o cargo de verificado. Ao concluir a configuração, o cargo também é removido aos utilizadores banidos que já o tenham.\n\n"
            "**Desativado:** os utilizadores banidos podem verificar-se aqui como qualquer outra pessoa, e os seus registos de verificação mostram um aviso de ⚠️ Cuidado para eles."
        ),
        help_global_sync=(
            "O O-SAVS mantém uma base de dados global de utilizadores verificados, para que as pessoas só tenham de se verificar uma vez.\n\n"
            "**Ativado:** os membros já verificados recebem o cargo automaticamente, por exemplo quando conclui a configuração ou quando entram.\n\n"
            "**Desativado:** carregam no botão de verificação no seu servidor para receber o cargo. Não precisam de um código novo.\n\n"
            "Se definir um cargo obrigatório de pré-verificação, os membros precisam dele primeiro."
        ),
    ),
    "fil": dict(
        btn_whats_this="Ano ito?",
        help_global_bans=(
            "Ang global na listahan ng ban ay shared na listahan ng mga Discord at VRChat account na na-ban ng mga O-SAVS Administrator.\n\n"
            "**Naka-on:** hindi makakapag-verify ang mga naka-ban na user sa server na ito at hindi sila makakakuha ng verified role. Inaalis din sa pagtatapos ng setup ang role sa mga naka-ban na user na mayroon na nito.\n\n"
            "**Naka-off:** makakapag-verify dito ang mga naka-ban na user gaya ng iba, at magpapakita ang iyong mga verification log ng ⚠️ Babala para sa kanila."
        ),
        help_global_sync=(
            "May global database ang O-SAVS ng mga verified na user, kaya minsan lang kailangang mag-verify ang mga tao.\n\n"
            "**Naka-on:** awtomatikong nakakakuha ng role ang mga miyembrong verified na, halimbawa kapag natapos mo ang setup o kapag sumali sila.\n\n"
            "**Naka-off:** pipindutin nila ang verify button sa iyong server para makuha ang role. Hindi nila kailangan ng bagong code.\n\n"
            "Kung nagtakda ka ng kailangang pre-verification role, kailangan muna ito ng mga miyembro."
        ),
    ),
    "he": dict(
        btn_whats_this="מה זה?",
        help_global_bans=(
            "רשימת החסימות הגלובלית היא רשימה משותפת של חשבונות Discord ו-VRChat שמנהלי O-SAVS חסמו.\n\n"
            "**פעיל:** משתמשים חסומים לא יכולים לעבור אימות בשרת הזה ולא יקבלו את תפקיד המאומתים. סיום ההגדרה מסיר את התפקיד גם ממשתמשים חסומים שכבר יש להם אותו.\n\n"
            "**כבוי:** משתמשים חסומים יכולים לעבור כאן אימות כמו כל אחד אחר, ויומני האימות שלך יציגו עבורם התראת ⚠️ זהירות."
        ),
        help_global_sync=(
            "O-SAVS מנהלת מאגר גלובלי של משתמשים מאומתים, כך שצריך לעבור אימות רק פעם אחת.\n\n"
            "**פעיל:** חברים שכבר אומתו מקבלים את התפקיד אוטומטית, למשל בסיום ההגדרה או בעת ההצטרפות שלהם.\n\n"
            "**כבוי:** הם לוחצים על כפתור האימות בשרת שלך כדי לקבל את התפקיד. הם לא צריכים קוד חדש.\n\n"
            "אם הגדרת תפקיד חובה לפני אימות, החברים צריכים לקבל אותו קודם."
        ),
    ),
    "fi": dict(
        btn_whats_this="Mikä tämä on?",
        help_global_bans=(
            "Maailmanlaajuinen porttikieltolista on jaettu luettelo Discord- ja VRChat-tileistä, jotka O-SAVS-ylläpitäjät ovat asettaneet porttikieltoon.\n\n"
            "**Päällä:** porttikiellossa olevat käyttäjät eivät voi vahvistaa itseään tällä palvelimella eivätkä saada vahvistettu-roolia. Asennuksen viimeistely poistaa roolin myös porttikiellossa olevilta käyttäjiltä, joilla se jo on.\n\n"
            "**Pois:** porttikiellossa olevat käyttäjät voivat vahvistaa itsensä täällä kuten kuka tahansa muu, ja vahvistuslokeissasi näkyy heistä ⚠️ Varoitus-ilmoitus."
        ),
        help_global_sync=(
            "O-SAVS ylläpitää maailmanlaajuista tietokantaa vahvistetuista käyttäjistä, joten ihmisten tarvitsee vahvistaa itsensä vain kerran.\n\n"
            "**Päällä:** jo vahvistetut jäsenet saavat roolin automaattisesti, esimerkiksi kun viimeistelet asennuksen tai kun he liittyvät.\n\n"
            "**Pois:** he painavat palvelimesi vahvistuspainiketta saadakseen roolin. He eivät tarvitse uutta koodia.\n\n"
            "Jos olet asettanut pakollisen esivahvistusroolin, jäsenillä on oltava se ensin."
        ),
    ),
    "ms": dict(
        btn_whats_this="Apakah ini?",
        help_global_bans=(
            "Senarai sekatan global ialah senarai kongsi akaun Discord dan VRChat yang telah disekat oleh Pentadbir O-SAVS.\n\n"
            "**Hidup:** pengguna yang disekat tidak boleh disahkan dalam pelayan ini dan tidak mendapat peranan disahkan. Menyelesaikan persediaan juga mengalih keluar peranan daripada pengguna yang disekat dan sudah memilikinya.\n\n"
            "**Mati:** pengguna yang disekat boleh membuat pengesahan di sini seperti orang lain, dan log pengesahan anda memaparkan notis ⚠️ Awas untuk mereka."
        ),
        help_global_sync=(
            "O-SAVS menyimpan pangkalan data global pengguna yang telah disahkan, jadi orang hanya perlu mengesahkan diri sekali.\n\n"
            "**Hidup:** ahli yang sudah disahkan mendapat peranan secara automatik, contohnya apabila anda menyelesaikan persediaan atau apabila mereka menyertai.\n\n"
            "**Mati:** mereka menekan butang pengesahan dalam pelayan anda untuk mendapat peranan. Mereka tidak memerlukan kod baharu.\n\n"
            "Jika anda menetapkan peranan prapengesahan yang diperlukan, ahli memerlukannya dahulu."
        ),
    ),
    "sk": dict(
        btn_whats_this="Čo je toto?",
        help_global_bans=(
            "Globálny zoznam banov je zdieľaný zoznam účtov Discord a VRChat, ktoré správcovia O-SAVS zabanovali.\n\n"
            "**Zapnuté:** zabanovaní používatelia sa na tomto serveri nemôžu overiť ani získať rolu overeného. Dokončenie nastavenia tiež odoberie rolu zabanovaným používateľom, ktorí ju už majú.\n\n"
            "**Vypnuté:** zabanovaní používatelia sa tu môžu overiť ako ktokoľvek iný a v tvojich protokoloch overenia sa pri nich zobrazí upozornenie ⚠️ Pozor."
        ),
        help_global_sync=(
            "O-SAVS vedie globálnu databázu overených používateľov, takže sa ľudia musia overiť iba raz.\n\n"
            "**Zapnuté:** už overení členovia dostanú rolu automaticky, napríklad keď dokončíš nastavenie alebo keď sa pripoja.\n\n"
            "**Vypnuté:** na získanie roly stlačia na tvojom serveri tlačidlo overenia. Nový kód nepotrebujú.\n\n"
            "Ak nastavíš povinnú rolu pred overením, členovia ju musia mať ako prvú."
        ),
    ),
    "hi": dict(
        btn_whats_this="यह क्या है?",
        help_global_bans=(
            "वैश्विक प्रतिबंध सूची Discord और VRChat खातों की एक साझा सूची है, जिन्हें O-SAVS एडमिनिस्ट्रेटर्स ने प्रतिबंधित किया है।\n\n"
            "**चालू:** प्रतिबंधित उपयोगकर्ता इस सर्वर में सत्यापित नहीं हो सकते और सत्यापित भूमिका नहीं पा सकते। सेटअप पूरा करने पर वे प्रतिबंधित उपयोगकर्ता भी इस भूमिका से हटा दिए जाते हैं जिनके पास यह पहले से है।\n\n"
            "**बंद:** प्रतिबंधित उपयोगकर्ता यहाँ किसी भी अन्य व्यक्ति की तरह सत्यापित हो सकते हैं, और आपके सत्यापन लॉग में उनके लिए ⚠️ सावधानी सूचना दिखती है।"
        ),
        help_global_sync=(
            "O-SAVS सत्यापित उपयोगकर्ताओं का एक वैश्विक डेटाबेस रखता है, इसलिए लोगों को केवल एक बार सत्यापित होना पड़ता है।\n\n"
            "**चालू:** पहले से सत्यापित सदस्यों को भूमिका अपने-आप मिल जाती है, जैसे सेटअप पूरा करने पर या उनके जुड़ने पर।\n\n"
            "**बंद:** भूमिका पाने के लिए वे आपके सर्वर में सत्यापित करने का बटन दबाते हैं। उन्हें नए कोड की ज़रूरत नहीं होती।\n\n"
            "यदि आपने अनिवार्य प्री-वेरिफ़िकेशन भूमिका सेट की है, तो सदस्यों को पहले वह भूमिका चाहिए।"
        ),
    ),
    "el": dict(
        btn_whats_this="Τι είναι αυτό;",
        help_global_bans=(
            "Η καθολική λίστα αποκλεισμών είναι μια κοινή λίστα λογαριασμών Discord και VRChat που έχουν αποκλειστεί από τους διαχειριστές του O-SAVS.\n\n"
            "**Ενεργό:** οι αποκλεισμένοι χρήστες δεν μπορούν να επαληθευτούν σε αυτόν τον διακομιστή ούτε να λάβουν τον ρόλο επαληθευμένου. Η ολοκλήρωση της ρύθμισης αφαιρεί τον ρόλο και από τους αποκλεισμένους χρήστες που τον έχουν ήδη.\n\n"
            "**Ανενεργό:** οι αποκλεισμένοι χρήστες μπορούν να επαληθευτούν εδώ όπως όλοι οι υπόλοιποι και τα αρχεία καταγραφής επαλήθευσης σας εμφανίζουν για αυτούς μια ειδοποίηση ⚠️ Προσοχή."
        ),
        help_global_sync=(
            "Το O-SAVS διατηρεί μια καθολική βάση δεδομένων επαληθευμένων χρηστών, ώστε οι άνθρωποι να χρειάζεται να επαληθευτούν μόνο μία φορά.\n\n"
            "**Ενεργό:** τα ήδη επαληθευμένα μέλη λαμβάνουν τον ρόλο αυτόματα, για παράδειγμα όταν ολοκληρώσετε τη ρύθμιση ή όταν συνδεθούν στον διακομιστή.\n\n"
            "**Ανενεργό:** πατούν το κουμπί επαλήθευσης στον διακομιστή σας για να λάβουν τον ρόλο. Δεν χρειάζονται νέο κωδικό.\n\n"
            "Αν ορίσετε υποχρεωτικό ρόλο προ-επαλήθευσης, τα μέλη τον χρειάζονται πρώτα."
        ),
    ),
    "da": dict(
        btn_whats_this="Hvad er det her?",
        help_global_bans=(
            "Den globale banliste er en fælles liste over Discord- og VRChat-konti, som O-SAVS-administratorer har udelukket.\n\n"
            "**Til:** udelukkede brugere kan ikke verificere sig på denne server eller få den verificerede rolle. Når du fuldfører opsætningen, fjernes rollen også fra udelukkede brugere, der allerede har den.\n\n"
            "**Fra:** udelukkede brugere kan verificere sig her som alle andre, og dine verifikationslogge viser en ⚠️ Advarsel om dem."
        ),
        help_global_sync=(
            "O-SAVS har en global database over verificerede brugere, så folk kun behøver at verificere sig én gang.\n\n"
            "**Til:** allerede verificerede medlemmer får rollen automatisk, for eksempel når du fuldfører opsætningen, eller når de kommer ind på serveren.\n\n"
            "**Fra:** de trykker på verifikationsknappen på din server for at få rollen. De behøver ikke en ny kode.\n\n"
            "Hvis du har angivet en påkrævet rolle før verifikation, skal medlemmerne have den først."
        ),
    ),
    "nb": dict(
        btn_whats_this="Hva er dette?",
        help_global_bans=(
            "Den globale utestengelseslisten er en delt liste over Discord- og VRChat-kontoer som O-SAVS-administratorer har utestengt.\n\n"
            "**På:** utestengte brukere kan ikke verifisere seg på denne serveren eller få den verifiserte rollen. Når du fullfører oppsettet, fjernes rollen også fra utestengte brukere som allerede har den.\n\n"
            "**Av:** utestengte brukere kan verifisere seg her som alle andre, og verifiseringsloggene dine viser en ⚠️ Advarsel om dem."
        ),
        help_global_sync=(
            "O-SAVS har en global database over verifiserte brukere, så folk bare trenger å verifisere seg én gang.\n\n"
            "**På:** medlemmer som allerede er verifisert, får rollen automatisk, for eksempel når du fullfører oppsettet eller når de blir med.\n\n"
            "**Av:** de trykker på verifiseringsknappen på serveren din for å få rollen. De trenger ikke en ny kode.\n\n"
            "Hvis du har angitt en obligatorisk rolle før verifisering, må medlemmene ha den først."
        ),
    ),
    "fa": dict(
        btn_whats_this="این چیست؟",
        help_global_bans=(
            "فهرست مسدودی سراسری یک فهرست مشترک از حساب‌های Discord و VRChat است که مدیران O-SAVS آن‌ها را مسدود کرده‌اند.\n\n"
            "**روشن:** کاربران مسدودشده نمی‌توانند در این سرور تأیید شوند و نقش تأییدشده را دریافت کنند. با پایان تنظیمات، این نقش از کاربران مسدودشده‌ای که از قبل آن را دارند نیز برداشته می‌شود.\n\n"
            "**خاموش:** کاربران مسدودشده می‌توانند مثل بقیه اینجا تأیید شوند و گزارش‌های تأیید شما برای آن‌ها اعلان ⚠️ هشدار نمایش می‌دهد."
        ),
        help_global_sync=(
            "O-SAVS یک پایگاه داده سراسری از کاربران تأییدشده نگه می‌دارد، بنابراین افراد فقط یک بار باید تأیید شوند.\n\n"
            "**روشن:** اعضایی که از قبل تأیید شده‌اند نقش را به‌صورت خودکار می‌گیرند، مثلاً هنگام پایان تنظیمات یا زمان پیوستنشان.\n\n"
            "**خاموش:** آن‌ها برای گرفتن نقش، دکمه تأیید را در سرور شما می‌زنند. به کد جدید نیازی ندارند.\n\n"
            "اگر نقش الزامی پیش از تأیید تعیین کرده باشید، اعضا ابتدا به آن نقش نیاز دارند."
        ),
    ),
    "sr": dict(
        btn_whats_this="Шта је ово?",
        help_global_bans=(
            "Глобална листа забрана је заједничка листа Discord и VRChat налога које су администратори O-SAVS-а забранили.\n\n"
            "**Укључено:** забрањени корисници не могу да се верификују на овом серверу нити да добију улогу верификованог. Завршетак подешавања уклања улогу и забрањеним корисницима који је већ имају.\n\n"
            "**Искључено:** забрањени корисници могу овде да се верификују као и сви остали, а ваши записници верификације за њих приказују обавештење ⚠️ Опрез."
        ),
        help_global_sync=(
            "O-SAVS води глобалну базу верификованих корисника, па људи морају да се верификују само једном.\n\n"
            "**Укључено:** већ верификовани чланови аутоматски добијају улогу, на пример када завршите подешавање или када се придруже.\n\n"
            "**Искључено:** они притискају дугме за верификацију на вашем серверу да би добили улогу. Нови код им није потребан.\n\n"
            "Ако поставите обавезну улогу пре верификације, чланови прво морају да је имају."
        ),
    ),
    "hr": dict(
        btn_whats_this="Što je ovo?",
        help_global_bans=(
            "Globalni popis zabrana zajednički je popis Discord i VRChat računa koje su administratori O-SAVS-a zabranili.\n\n"
            "**Uključeno:** zabranjeni korisnici ne mogu se potvrditi na ovom poslužitelju niti dobiti ulogu potvrđenog. Završetak postavljanja uklanja ulogu i zabranjenim korisnicima koji je već imaju.\n\n"
            "**Isključeno:** zabranjeni korisnici ovdje se mogu potvrditi kao i svi ostali, a vaši zapisnici potvrde za njih prikazuju obavijest ⚠️ Oprez."
        ),
        help_global_sync=(
            "O-SAVS vodi globalnu bazu potvrđenih korisnika pa se ljudi trebaju potvrditi samo jednom.\n\n"
            "**Uključeno:** već potvrđeni članovi automatski dobivaju ulogu, na primjer kad završite postavljanje ili kad se pridruže.\n\n"
            "**Isključeno:** pritišću gumb za potvrdu na vašem poslužitelju kako bi dobili ulogu. Novi kôd im nije potreban.\n\n"
            "Ako postavite obveznu ulogu prije potvrde, članovi je prvo moraju imati."
        ),
    ),
    "bn": dict(
        btn_whats_this="এটা কী?",
        help_global_bans=(
            "বৈশ্বিক নিষেধাজ্ঞা তালিকা হলো Discord ও VRChat অ্যাকাউন্টের একটি যৌথ তালিকা, যেগুলো O-SAVS অ্যাডমিনিস্ট্রেটররা নিষিদ্ধ করেছেন।\n\n"
            "**চালু:** নিষিদ্ধ ব্যবহারকারীরা এই সার্ভারে যাচাই করতে পারবেন না এবং যাচাইকৃত রোল পাবেন না। সেটআপ শেষ করলে যাদের কাছে রোলটি আগে থেকেই আছে, সেই নিষিদ্ধ ব্যবহারকারীদের কাছ থেকেও তা সরিয়ে নেওয়া হয়।\n\n"
            "**বন্ধ:** নিষিদ্ধ ব্যবহারকারীরা অন্য সবার মতোই এখানে যাচাই করতে পারবেন, আর আপনার যাচাইকরণ লগে তাদের জন্য ⚠️ সতর্কতা বিজ্ঞপ্তি দেখাবে।"
        ),
        help_global_sync=(
            "O-SAVS যাচাইকৃত ব্যবহারকারীদের একটি বৈশ্বিক ডেটাবেস রাখে, তাই মানুষকে শুধু একবারই যাচাই করতে হয়।\n\n"
            "**চালু:** আগেই যাচাইকৃত সদস্যরা স্বয়ংক্রিয়ভাবে রোল পান, যেমন আপনি সেটআপ শেষ করলে বা তারা যোগ দিলে।\n\n"
            "**বন্ধ:** রোল পেতে তারা আপনার সার্ভারে যাচাই বোতাম চাপেন। তাদের নতুন কোডের দরকার হয় না।\n\n"
            "আপনি যদি আবশ্যিক প্রি-ভেরিফিকেশন রোল সেট করে থাকেন, তবে সদস্যদের আগে সেটি লাগবে।"
        ),
    ),
    "bg": dict(
        btn_whats_this="Какво е това?",
        help_global_bans=(
            "Глобалният списък със забрани е споделен списък с акаунти в Discord и VRChat, които администраторите на O-SAVS са забранили.\n\n"
            "**Включено:** забранените потребители не могат да се потвърдят на този сървър и не получават ролята на потвърден. Завършването на настройката премахва ролята и от забранените потребители, които вече я имат.\n\n"
            "**Изключено:** забранените потребители могат да се потвърдят тук като всички останали, а вашите дневници за потвърждение показват за тях известие ⚠️ Внимание."
        ),
        help_global_sync=(
            "O-SAVS поддържа глобална база данни с потвърдени потребители, така че хората трябва да се потвърдят само веднъж.\n\n"
            "**Включено:** вече потвърдените членове получават ролята автоматично, например когато завършите настройката или когато се присъединят.\n\n"
            "**Изключено:** те натискат бутона за потвърждение във вашия сървър, за да получат ролята. Не им е нужен нов код.\n\n"
            "Ако сте задали задължителна роля преди потвърждаване, членовете първо се нуждаят от нея."
        ),
    ),
    "ca": dict(
        btn_whats_this="Què és això?",
        help_global_bans=(
            "La llista global de bloqueigs és una llista compartida de comptes de Discord i VRChat que els administradors d'O-SAVS han bloquejat.\n\n"
            "**Activat:** els usuaris bloquejats no es poden verificar en aquest servidor ni obtenir el rol de verificat. En acabar la configuració, també s'elimina el rol dels usuaris bloquejats que ja el tenen.\n\n"
            "**Desactivat:** els usuaris bloquejats es poden verificar aquí com qualsevol altre, i els teus registres de verificació mostren per a ells un avís de ⚠️ Precaució."
        ),
        help_global_sync=(
            "O-SAVS manté una base de dades global d'usuaris verificats, així que només cal verificar-se una vegada.\n\n"
            "**Activat:** els membres ja verificats reben el rol automàticament, per exemple quan acabes la configuració o quan s'hi uneixen.\n\n"
            "**Desactivat:** premen el botó de verificació al teu servidor per obtenir el rol. No necessiten un codi nou.\n\n"
            "Si has definit un rol de preverificació obligatori, els membres el necessiten primer."
        ),
    ),
}
for _code, _strings in _WHATS_THIS.items():
    _MESSAGES[_code].update(_strings)

_TOGGLE_OPTIONS = {
    "en": ('Keep it on', 'Turn it off'),
    "de": ('Eingeschaltet lassen', 'Ausschalten'),
    "es": ('Dejarlo activado', 'Desactivarlo'),
    "es-419": ('Dejarlo activado', 'Desactivarlo'),
    "it": ('Lascia attivo', 'Disattiva'),
    "hu": ('Maradjon bekapcsolva', 'Kikapcsolás'),
    "nl": ('Aan laten', 'Uitzetten'),
    "pl": ('Pozostaw włączone', 'Wyłącz'),
    "pt-BR": ('Manter ativado', 'Desativar'),
    "ro": ('Păstrează activat', 'Dezactivează'),
    "sv": ('Behåll på', 'Stäng av'),
    "vi": ('Giữ bật', 'Tắt đi'),
    "tr": ('Açık kalsın', 'Kapat'),
    "cs": ('Nechat zapnuté', 'Vypnout'),
    "ru": ('Оставить включённым', 'Выключить'),
    "uk": ('Залишити увімкненим', 'Вимкнути'),
    "th": ('เปิดไว้ต่อไป', 'ปิดใช้งาน'),
    "zh-CN": ('保持开启', '关闭'),
    "zh-TW": ('保持開啟', '關閉'),
    "ja": ('オンのままにする', 'オフにする'),
    "ko": ('켜 두기', '끄기'),
    "fr": ('Laisser activé', 'Désactiver'),
    "ar": ('إبقاؤه مفعّلاً', 'إيقافه'),
    "id": ('Tetap aktifkan', 'Matikan'),
    "pt-PT": ('Manter ativado', 'Desativar'),
    "fil": ('Panatilihing naka-on', 'I-off'),
    "he": ('להשאיר מופעל', 'לכבות'),
    "fi": ('Pidä päällä', 'Poista käytöstä'),
    "ms": ('Kekalkan hidup', 'Matikan'),
    "sk": ('Nechať zapnuté', 'Vypnúť'),
    "hi": ('चालू रहने दें', 'बंद करें'),
    "el": ('Να μείνει ενεργό', 'Απενεργοποίηση'),
    "da": ('Lad den være slået til', 'Slå fra'),
    "nb": ('La den stå på', 'Slå av'),
    "fa": ('روشن بماند', 'خاموش شود'),
    "sr": ('Остави укључено', 'Искључи'),
    "hr": ('Ostavi uključeno', 'Isključi'),
    "bn": ('চালু রাখুন', 'বন্ধ করুন'),
    "bg": ('Остави включено', 'Изключи'),
    "ca": ('Deixa-ho activat', 'Desactiva-ho'),
}
for _code, (_on, _off) in _TOGGLE_OPTIONS.items():
    _MESSAGES[_code].update(opt_keep_on=_on, opt_turn_off=_off)

_CAUTION_TEXT = {
    "en": ("Caution", "This user is on the global banned user database. If you want the reason they are on that database, you can create a support ticket in {support}."),
    "de": ("Achtung", "Dieser Nutzer steht in der globalen Sperrdatenbank. Wenn du den Grund dafür wissen möchtest, kannst du ein Support-Ticket in {support} erstellen."),
    "es": ("Precaución", "Este usuario está en la base de datos global de usuarios bloqueados. Si quieres saber el motivo, puedes abrir un ticket de soporte en {support}."),
    "es-419": ("Precaución", "Este usuario está en la base de datos global de usuarios bloqueados. Si quieres saber el motivo, puedes crear un ticket de soporte en {support}."),
    "it": ("Attenzione", "Questo utente è nel database globale degli utenti bannati. Se vuoi conoscere il motivo, puoi aprire un ticket di supporto in {support}."),
    "hu": ("Figyelem", "Ez a felhasználó szerepel a globálisan kitiltottak adatbázisában. Ha tudni szeretnéd az okát, nyithatsz egy támogatási jegyet itt: {support}."),
    "nl": ("Let op", "Deze gebruiker staat in de globale database van gebande gebruikers. Wil je de reden weten, maak dan een supportticket aan in {support}."),
    "pl": ("Uwaga", "Ten użytkownik znajduje się w globalnej bazie zbanowanych. Jeśli chcesz poznać powód, możesz utworzyć zgłoszenie do pomocy w {support}."),
    "pt-BR": ("Cuidado", "Este usuário está no banco de dados global de usuários banidos. Se quiser saber o motivo, você pode abrir um ticket de suporte em {support}."),
    "ro": ("Atenție", "Acest utilizator se află în baza de date globală a utilizatorilor interziși. Dacă vrei să afli motivul, poți crea un tichet de suport în {support}."),
    "sv": ("Varning", "Den här användaren finns i den globala databasen över bannade användare. Vill du veta varför kan du skapa ett supportärende i {support}."),
    "vi": ("Cảnh báo", "Người dùng này nằm trong cơ sở dữ liệu cấm toàn cầu. Nếu muốn biết lý do, bạn có thể tạo phiếu hỗ trợ tại {support}."),
    "tr": ("Dikkat", "Bu kullanıcı küresel yasaklı kullanıcı veritabanında bulunuyor. Nedenini öğrenmek istersen {support} sunucusunda bir destek talebi oluşturabilirsin."),
    "cs": ("Pozor", "Tento uživatel je v globální databázi zabanovaných. Pokud chceš znát důvod, můžeš vytvořit tiket podpory v {support}."),
    "ru": ("Внимание", "Этот пользователь находится в глобальной базе забаненных. Чтобы узнать причину, создайте обращение в поддержку в {support}."),
    "uk": ("Увага", "Цей користувач є в глобальній базі забанених. Щоб дізнатися причину, створіть звернення до підтримки в {support}."),
    "th": ("ข้อควรระวัง", "ผู้ใช้นี้อยู่ในฐานข้อมูลผู้ใช้ที่ถูกแบนสากล หากต้องการทราบเหตุผล คุณสามารถเปิดตั๋วช่วยเหลือได้ที่ {support}"),
    "zh-CN": ("注意", "该用户在全局封禁用户数据库中。如需了解原因，可以在 {support} 提交支持工单。"),
    "zh-TW": ("注意", "此使用者位於全域封鎖使用者資料庫中。如需了解原因，可以在 {support} 開立支援工單。"),
    "ja": ("注意", "このユーザーはグローバルBANデータベースに登録されています。理由を知りたい場合は、{support} でサポートチケットを作成してください。"),
    "ko": ("주의", "이 사용자는 전체 차단 사용자 데이터베이스에 등록되어 있습니다. 사유를 알고 싶다면 {support}에서 지원 티켓을 생성하세요."),
    "fr": ("Attention", "Cet utilisateur figure dans la base de données globale des utilisateurs bannis. Pour en connaître la raison, vous pouvez créer un ticket d'assistance sur {support}."),
    "ar": ("تنبيه", "هذا المستخدم مدرج في قاعدة بيانات المستخدمين المحظورين عالمياً. لمعرفة السبب، يمكنك إنشاء تذكرة دعم في {support}."),
    "id": ("Perhatian", "Pengguna ini ada di basis data pengguna yang diban global. Jika ingin mengetahui alasannya, Anda dapat membuat tiket dukungan di {support}."),
    "pt-PT": ("Cuidado", "Este utilizador está na base de dados global de utilizadores banidos. Se quiser saber o motivo, pode criar um ticket de suporte em {support}."),
    "fil": ("Babala", "Ang user na ito ay nasa global database ng mga naka-ban. Kung gusto mong malaman ang dahilan, maaari kang gumawa ng support ticket sa {support}."),
    "he": ("זהירות", "המשתמש הזה נמצא במאגר המשתמשים החסומים הגלובלי. אם ברצונך לדעת את הסיבה, אפשר לפתוח פנייה לתמיכה ב-{support}."),
    "fi": ("Varoitus", "Tämä käyttäjä on maailmanlaajuisessa porttikieltotietokannassa. Jos haluat tietää syyn, voit luoda tukipyynnön täällä: {support}."),
    "ms": ("Awas", "Pengguna ini berada dalam pangkalan data pengguna yang disekat global. Jika anda mahu tahu sebabnya, anda boleh membuat tiket sokongan di {support}."),
    "sk": ("Pozor", "Tento používateľ je v globálnej databáze zabanovaných. Ak chceš poznať dôvod, môžeš vytvoriť tiket podpory v {support}."),
    "hi": ("सावधानी", "यह उपयोगकर्ता वैश्विक प्रतिबंधित उपयोगकर्ता डेटाबेस में है। कारण जानने के लिए आप {support} में सहायता टिकट बना सकते हैं।"),
    "el": ("Προσοχή", "Αυτός ο χρήστης βρίσκεται στην καθολική βάση αποκλεισμένων χρηστών. Αν θέλετε να μάθετε τον λόγο, μπορείτε να ανοίξετε αίτημα υποστήριξης στο {support}."),
    "da": ("Advarsel", "Denne bruger står i den globale database over udelukkede brugere. Vil du kende årsagen, kan du oprette en supportsag i {support}."),
    "nb": ("Advarsel", "Denne brukeren står i den globale databasen over utestengte brukere. Vil du vite grunnen, kan du opprette en supportsak i {support}."),
    "fa": ("هشدار", "این کاربر در پایگاه داده سراسری کاربران مسدودشده قرار دارد. برای دانستن دلیل آن می‌توانید در {support} تیکت پشتیبانی بسازید."),
    "sr": ("Опрез", "Овај корисник се налази у глобалној бази забрањених корисника. Ако желите да сазнате разлог, можете отворити тикет за подршку у {support}."),
    "hr": ("Oprez", "Ovaj korisnik nalazi se u globalnoj bazi zabranjenih korisnika. Ako želite saznati razlog, možete otvoriti zahtjev za podršku u {support}."),
    "bn": ("সতর্কতা", "এই ব্যবহারকারী বৈশ্বিক নিষিদ্ধ ব্যবহারকারী ডেটাবেসে আছেন। কারণ জানতে চাইলে {support}-এ একটি সাপোর্ট টিকিট তৈরি করতে পারেন।"),
    "bg": ("Внимание", "Този потребител е в глобалната база със забранени потребители. Ако искате да знаете причината, можете да създадете тикет за поддръжка в {support}."),
    "ca": ("Precaució", "Aquest usuari és a la base de dades global d'usuaris bloquejats. Si vols saber-ne el motiu, pots crear un tiquet de suport a {support}."),
}

for _code, (_title, _body) in _CAUTION_TEXT.items():
    _MESSAGES[_code].update(caution_title=_title, caution_body=_body)

def get_text(key: str, code=None, **values) -> str:
    table = _MESSAGES.get(code or DEFAULT_LANGUAGE, _MESSAGES[DEFAULT_LANGUAGE])
    text = table.get(key) or _MESSAGES[DEFAULT_LANGUAGE][key]
    values.setdefault("support", SUPPORT)
    return re.sub(r"\{(\w+)\}", lambda m: str(values.get(m.group(1), m.group(0))), text)

_LANG_SELECT_TEXT = {
    "en": ("🌐 Select Language (1-25)...", "🌐 Select Language (26-40)...", "🌐 Language Selection", "Choose your preferred language from the menus below:"),
    "de": ("🌐 Sprache wählen (1-25)...", "🌐 Sprache wählen (26-40)...", "🌐 Sprachauswahl", "Wähle deine bevorzugte Sprache aus den Menüs unten:"),
    "es": ("🌐 Seleccionar idioma (1-25)...", "🌐 Seleccionar idioma (26-40)...", "🌐 Selección de idioma", "Elige tu idioma preferido en los menús de abajo:"),
    "es-419": ("🌐 Seleccionar idioma (1-25)...", "🌐 Seleccionar idioma (26-40)...", "🌐 Selección de idioma", "Elige tu idioma preferido en los menús de abajo:"),
    "it": ("🌐 Seleziona lingua (1-25)...", "🌐 Seleziona lingua (26-40)...", "🌐 Selezione della lingua", "Scegli la tua lingua preferita dai menu sottostanti:"),
    "hu": ("🌐 Nyelv kiválasztása (1-25)...", "🌐 Nyelv kiválasztása (26-40)...", "🌐 Nyelvválasztás", "Válaszd ki a kívánt nyelvet az alábbi menükből:"),
    "nl": ("🌐 Selecteer taal (1-25)...", "🌐 Selecteer taal (26-40)...", "🌐 Taalselectie", "Kies je gewenste taal in de onderstaande menu's:"),
    "pl": ("🌐 Wybierz język (1-25)...", "🌐 Wybierz język (26-40)...", "🌐 Wybór języka", "Wybierz preferowany język z poniższych menu:"),
    "pt-BR": ("🌐 Selecionar idioma (1-25)...", "🌐 Selecionar idioma (26-40)...", "🌐 Seleção de idioma", "Escolha seu idioma preferido nos menus abaixo:"),
    "ro": ("🌐 Selectează limba (1-25)...", "🌐 Selectează limba (26-40)...", "🌐 Selecția limbii", "Alege limba preferată din meniurile de mai jos:"),
    "sv": ("🌐 Välj språk (1-25)...", "🌐 Välj språk (26-40)...", "🌐 Språkval", "Välj ditt föredragna språk från menyerna nedan:"),
    "vi": ("🌐 Chọn ngôn ngữ (1-25)...", "🌐 Chọn ngôn ngữ (26-40)...", "🌐 Chọn ngôn ngữ", "Chọn ngôn ngữ ưa thích của bạn từ các menu bên dưới:"),
    "tr": ("🌐 Dil Seçin (1-25)...", "🌐 Dil Seçin (26-40)...", "🌐 Dil Seçimi", "Aşağıdaki menülerden tercih ettiğiniz dili seçin:"),
    "cs": ("🌐 Vybrat jazyk (1-25)...", "🌐 Vybrat jazyk (26-40)...", "🌐 Výběr jazyka", "Vyberte si preferovaný jazyk z níže uvedených nabídek:"),
    "ru": ("🌐 Выберите язык (1-25)...", "🌐 Выберите язык (26-40)...", "🌐 Выбор языка", "Выберите предпочитаемый язык из меню ниже:"),
    "uk": ("🌐 Виберіть мову (1-25)...", "🌐 Виберіть мову (26-40)...", "🌐 Вибір мови", "Виберіть бажану мову з меню нижче:"),
    "th": ("🌐 เลือกภาษา (1-25)...", "🌐 เลือกภาษา (26-40)...", "🌐 การเลือกภาษา", "เลือกภาษาที่คุณต้องการจากเมนูด้านล่าง:"),
    "zh-CN": ("🌐 选择语言 (1-25)...", "🌐 选择语言 (26-40)...", "🌐 语言选择", "请从下方的菜单中选择你偏好的语言："),
    "zh-TW": ("🌐 選擇語言 (1-25)...", "🌐 選擇語言 (26-40)...", "🌐 語言選擇", "請從下方的選單中選擇你偏好的語言："),
    "ja": ("🌐 言語を選択 (1-25)...", "🌐 言語を選択 (26-40)...", "🌐 言語選択", "下のメニューから希望する言語を選択してください："),
    "ko": ("🌐 언어 선택 (1-25)...", "🌐 언어 선택 (26-40)...", "🌐 언어 선택", "아래 메뉴에서 선호하는 언어를 선택하세요:"),
    "fr": ("🌐 Sélectionner la langue (1-25)...", "🌐 Sélectionner la langue (26-40)...", "🌐 Sélection de la langue", "Choisissez votre langue préférée dans les menus ci-dessous :"),
    "ar": ("🌐 اختر اللغة (1-25)...", "🌐 اختر اللغة (26-40)...", "🌐 اختيار اللغة", "اختر لغتك المفضلة من القوائم أدناه:"),
    "id": ("🌐 Pilih Bahasa (1-25)...", "🌐 Pilih Bahasa (26-40)...", "🌐 Pemilihan Bahasa", "Pilih bahasa preferensi Anda dari menu di bawah ini:"),
    "pt-PT": ("🌐 Selecionar idioma (1-25)...", "🌐 Selecionar idioma (26-40)...", "🌐 Seleção de idioma", "Escolha o seu idioma preferido nos menus abaixo:"),
    "fil": ("🌐 Piliin ang Wika (1-25)...", "🌐 Piliin ang Wika (26-40)...", "🌐 Pagpili ng Wika", "Piliin ang iyong gustong wika mula sa mga menu sa ibaba:"),
    "he": ("🌐 בחר שפה (1-25)...", "🌐 בחר שפה (26-40)...", "🌐 בחירת שפה", "בחר את השפה המועדפת עליך מהתפריטים שלהלן:"),
    "fi": ("🌐 Valitse kieli (1-25)...", "🌐 Valitse kieli (26-40)...", "🌐 Kielen valinta", "Valitse haluamasi kieli alla olevista valikoista:"),
    "ms": ("🌐 Pilih Bahasa (1-25)...", "🌐 Pilih Bahasa (26-40)...", "🌐 Pemilihan Bahasa", "Pilih bahasa pilihan anda daripada menu di bawah:"),
    "sk": ("🌐 Vybrať jazyk (1-25)...", "🌐 Vybrať jazyk (26-40)...", "🌐 Výber jazyka", "Vyber si preferovaný jazyk z menu nižšie:"),
    "hi": ("🌐 भाषा चुनें (1-25)...", "🌐 भाषा चुनें (26-40)...", "🌐 भाषा चयन", "नीचे दिए गए मेनू से अपनी पसंद की भाषा चुनें:"),
    "el": ("🌐 Επιλογή γλώσσας (1-25)...", "🌐 Επιλογή γλώσσας (26-40)...", "🌐 Επιλογή Γλώσσας", "Επιλέξτε την προτιμώμενη γλώσσα σας από τα παρακάτω μενού:"),
    "da": ("🌐 Vælg sprog (1-25)...", "🌐 Vælg sprog (26-40)...", "🌐 Sprogval", "Vælg dit foretrukne sprog i nedenstående menuer:"),
    "nb": ("🌐 Velg språk (1-25)...", "🌐 Velg språk (26-40)...", "🌐 Sprogvalg", "Velg ditt foretrukne språk fra menyene nedenfor:"),
    "fa": ("🌐 انتخاب زبان (1-25)...", "🌐 انتخاب زبان (26-40)...", "🌐 انتخاب زبان", "زبان مورد نظر خود را از منوی زیر انتخاب کنید:"),
    "sr": ("🌐 Изаберите језик (1-25)...", "🌐 Изаберите језик (26-40)...", "🌐 Избор језика", "Изаберите жељени језик из менија испод:"),
    "hr": ("🌐 Odaberi jezik (1-25)...", "🌐 Odaberi jezik (26-40)...", "🌐 Odabir jezika", "Odaberi željeni jezik iz izbornika u nastavku:"),
    "bn": ("🌐 ভাষা নির্বাচন করুন (1-25)...", "🌐 ভাষা নির্বাচন করুন (26-40)...", "🌐 ভাষা নির্বাচন", "নিচের মেনুগুলো থেকে আপনার পছন্দের ভাষা বেছে নিন:"),
    "bg": ("🌐 Изберете език (1-25)...", "🌐 Изберете език (26-40)...", "🌐 Избор на език", "Изберете предпочитания от вас език от менютата по-долу:"),
    "ca": ("🌐 Selecciona l'idioma (1-25)...", "🌐 Selecciona l'idioma (26-40)...", "🌐 Selecció d'idioma", "Tria el teu idioma preferit als menús següents:"),
}

def get_lang_select_text(code) -> tuple[str, str, str, str]:
    return _LANG_SELECT_TEXT.get(code or DEFAULT_LANGUAGE, _LANG_SELECT_TEXT[DEFAULT_LANGUAGE])

HIDDEN_LANGUAGES: dict[str, Language] = {}
HIDDEN_SEQUENCES: dict[str, list[str]] = {}
HIDDEN_UNLOCK_LABELS: dict[str, str] = {}

_HIDDEN_TABLES = {
    "start": (_START, 2),
    "buttons": (_BUTTONS, 2),
    "bio_panel": (_BIO_PANEL, 4),
    "panel_subtitle": (_PANEL_SUBTITLE, None),
    "wizard": (_WIZARD, len(_WIZARD_KEYS)),
    "vrc_modal": (_VRC_MODAL, 2),
    "notice_titles": (_NOTICE_TITLES, 3),
    "messages": (_MESSAGES, None),
    "lang_select_text": (_LANG_SELECT_TEXT, 4),
}

def _load_hidden_languages():
    try:
        from data import hidden_languages
    except ImportError:
        return

    for code, entry in hidden_languages.HIDDEN.items():
        if code in LANGUAGES:
            logging.warning(f"[Hidden Languages] '{code}' already exists in LANGUAGES, skipped")
            continue

        try:
            language = Language(code, *entry["language"])
            sequence = list(entry["sequence"])
            tables = {}
            for name, (_, size) in _HIDDEN_TABLES.items():
                value = entry[name]
                if size is not None and len(value) != size:
                    raise ValueError(f"'{name}' needs {size} items, got {len(value)}")
                tables[name] = value
        except (KeyError, TypeError, ValueError) as e:
            logging.warning(f"[Hidden Languages] '{code}' skipped: {e!r}")
            continue

        HIDDEN_LANGUAGES[code] = language
        HIDDEN_SEQUENCES[code] = sequence
        HIDDEN_UNLOCK_LABELS[code] = entry.get("unlock_label") or f"Switch to {language.native}"
        for name, value in tables.items():
            _HIDDEN_TABLES[name][0][code] = value

_load_hidden_languages()
