# Manthan Jankari Auto Blogger - Setup Guide

Hindi Google Discover website ke liye auto blogger. Social Kit Tools wale
pipeline par bana hai, categories: Finance, Sarkari Yojana, Auto, Cricket,
Lifestyle, Entertainment. Article Hindi (Devanagari) me publish hoga.

## Zip me kya hai
- auto_blogger_mj/  -> pura code package (repo ke root me ye folder rakho)
- github-workflow/auto-publish-mj.yml -> GitHub Actions workflow. Repo me ise .github/workflows/ folder ke andar rakho (schedule NAHI hai, cron-job se chalega)
- theme/theme-manthan-jankari-v2.xml -> Blogger theme (Manthan logo + blue color same, Social Kit wale feature: alerts box, aur padhein, reading progress, back to top, nayi category menu)

## Step 1: Naya GitHub repo banao
- Naya repo banao, naam: manthan-jankari-auto-blogger
- Repo PUBLIC rakho, warna article ki image ka URL nahi khulega
- Zip ke andar ki saari files repo me upload/push karo
- API key repo me kabhi mat dalna, sirf GitHub Secrets me dalna hai
  (Repo > Settings > Secrets and variables > Actions > New repository secret)

## Step 2: API keys banao (ek ek karke)
IMPORTANT: Ye keys mujhe chat me mat bhejna. Seedha GitHub Secrets me dalna.

### Zaroori (bina inke publish nahi hoga)
1. GEMINI_API_KEY
   - https://aistudio.google.com/apikey par jao
   - Naya project banao (Social Kit wala project use mat karo, quota alag rakho)
   - Create API key, copy karke secret me dalo
2. Blogger wale 4 secret:
   - BLOGGER_BLOG_ID: Blogger Dashboard > Settings > sabse neeche Blog ID
   - Google Cloud: https://console.cloud.google.com/ par naya project banao
   - Blogger API enable karo: https://console.cloud.google.com/apis/library/blogger.googleapis.com
   - APIs & Services > Credentials > Create OAuth client ID > Web application
   - Redirect URI me ye dalo: https://developers.google.com/oauthplayground
   - Client ID aur Client Secret milenge: BLOGGER_CLIENT_ID, BLOGGER_CLIENT_SECRET
   - Refresh token ke liye: https://developers.google.com/oauthplayground
     * Upar gear icon > Use your own OAuth credentials > apna Client ID/Secret dalo
     * Left side me scope dalo: https://www.googleapis.com/auth/blogger
     * Authorize karo (Manthan wale Blogger account se login)
     * Exchange authorization code for tokens > Refresh token copy karo
     * Wahi BLOGGER_REFRESH_TOKEN secret hai

### Backup model (Gemini quota khatm ho to ye chalenge)
3. GROQ_API_KEY: https://console.groq.com/keys
4. NVIDIA_API_KEY: https://build.nvidia.com/ (login karke API key banao)
5. OPENROUTER_API_KEY: https://openrouter.ai/keys

### Optional (baad me bhi chalega)
6. HF_TOKEN: https://huggingface.co/settings/tokens (image backup ke liye)
7. TELEGRAM_BOT_TOKEN + TELEGRAM_CHAT_ID: Telegram par @BotFather se bot banao
8. Baaki social wale secret workflow file me likhe hain, jo chahiye wahi dalo

## Step 3: Cron-job setup (GitHub schedule nahi hai)
- GitHub token banao: https://github.com/settings/personal-access-tokens/new
  * Sirf is repo ke liye, permission: Actions = Read and write
- cron-job.org par job banao:
  * URL: https://api.github.com/repos/TUMHARA_USERNAME/manthan-jankari-auto-blogger/actions/workflows/auto-publish-mj.yml/dispatches
  * Method: POST
  * Headers: Authorization: Bearer TUMHARA_TOKEN
             Accept: application/vnd.github+json
  * Body: {"ref":"main"}
- Timing: shuruaat me har 2 ghante me 1 run rakho (roz 12). Quota sambhal jaye to badhana.
- Token cron-job me dalna hai, mujhe nahi bhejna.

## Step 4: Theme lagao
- Blogger > Theme > Customize ke paas arrow > Restore > theme-manthan-jankari-v2.xml upload karo
- Theme me alerts box ka link https://t.me/ hai, use apne Telegram/WhatsApp channel link se badal dena
- Menu me 6 category pehle se hain, label bilkul yahi rakho: Finance, Sarkari Yojana, Auto, Cricket, Lifestyle, Entertainment

## Image aur real face wali baat
- Image AI se banti hai: aam Indian aadmi/aunty/student/kisan ka natural real-looking chehra, Indian mahaul me
- Kisi asli celebrity, cricketer, actor ya neta ka chehra AI se NAHI banega, ye jaan bujh kar roka hai.
  Aisi photo Discover par misleading thumbnail mani jati hai aur site ko nuksan hoga.
- Kisi khaas insaan ki khabar ho to image me usi mahaul ka aam insaan, stadium, bheed, ya cheez dikhegi.
- Image me Hindi text nahi hoga, AI Devanagari bigaad deta hai.

## Pehla test
- GitHub repo > Actions > Manthan Jankari Auto-Publish > Run workflow
- dry_run = true pehle chalao, log dekho
- Phir dry_run = false karke asal publish test karo
- Log me Published! URL aaya matlab post gaya
