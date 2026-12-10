#!/usr/bin/env python3
"""Add the shared Firebase database, sign-in and browser downloads to an Excellanz Payroll
HTML file exported from Claude.  Usage:  python3 tools/add_shared_database.py index.html
Safe to run twice: a file that already has FIREBASE_CONFIG is left alone."""
import sys
B={'CFG': '<script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js"></script>\n<script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-auth-compat.js"></script>\n<script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore-compat.js"></script>\n<script>\n/* ===== FIREBASE SETTINGS: paste your project\'s values here (Firebase console > Project settings > Your apps > Web app) =====\n   Leave apiKey empty to keep the old behaviour (data saved only in this browser). */\nwindow.FIREBASE_CONFIG={\n  apiKey:"AIzaSyCTTw9XHQgELHV-5PWgZBvFOD5qTuZwg74",\n  authDomain:"excellanz-payroll.firebaseapp.com",\n  projectId:"excellanz-payroll",\n  storageBucket:"excellanz-payroll.firebasestorage.app",\n  messagingSenderId:"622152453486",\n  appId:"1:622152453486:web:5c6370658aa66684ae857f"\n};\n</script>\n', 'LOGIN': '<div class="sync" id="sync"></div><button class="btn signout" id="signout" hidden>Sign out</button></div></div>\n<div id="login" class="loginbg" hidden><form class="loginbox" id="loginForm">\n  <h2>Excellanz Payroll</h2><p class="muted">Sign in to open the shared payroll data.</p>\n  <label>Email<input type="email" id="lgEmail" autocomplete="username" required></label>\n  <label>Password<input type="password" id="lgPass" autocomplete="current-password" required></label>\n  <div id="lgErr" class="lgerr"></div>\n  <button class="btn pri" type="submit">Sign in</button>\n  <button class="btn linkbtn" type="button" id="lgReset">Forgot password?</button>\n</form></div>', 'CSS': '.signout{margin-left:12px;padding:5px 10px;font-size:12px}\n.loginbg{position:fixed;inset:0;background:var(--bg);display:flex;align-items:center;justify-content:center;z-index:100;padding:16px}\n.loginbg[hidden]{display:none}\n.loginbox{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:28px;width:100%;max-width:360px;display:flex;flex-direction:column;gap:12px}\n.loginbox h2{margin:0;font-family:Poppins,sans-serif}.loginbox p{margin:0}\n.loginbox label{display:flex;flex-direction:column;gap:4px;font-size:13px;font-weight:600}\n.loginbox input{padding:9px 10px;border:1px solid var(--line);border-radius:7px;font:inherit}\n.lgerr{color:#A12A1B;font-size:13px;min-height:1em}\n.linkbtn{background:none;border:none;color:var(--muted);font-weight:500}\n', 'FB': "/* ---------------- Firebase sign-in ---------------- */\nfunction fbSignIn(cfg){\n  firebase.initializeApp(cfg);\n  const auth=firebase.auth();\n  const box=document.getElementById('login'),err=document.getElementById('lgErr'),out=document.getElementById('signout');\n  const msg=e=>({'auth/invalid-credential':'Wrong email or password.','auth/wrong-password':'Wrong email or password.','auth/user-not-found':'Wrong email or password.','auth/invalid-email':'That email address is not valid.','auth/too-many-requests':'Too many attempts. Wait a few minutes and try again.','auth/network-request-failed':'No internet connection.'})[e&&e.code]||'Could not sign in. '+(e&&e.message||'');\n  document.getElementById('loginForm').onsubmit=ev=>{ev.preventDefault();err.textContent='Signing in…';\n    auth.signInWithEmailAndPassword(document.getElementById('lgEmail').value.trim(),document.getElementById('lgPass').value).catch(e=>err.textContent=msg(e))};\n  document.getElementById('lgReset').onclick=()=>{const em=document.getElementById('lgEmail').value.trim();\n    if(!em){err.textContent='Type your email above first.';return}\n    auth.sendPasswordResetEmail(em).then(()=>err.textContent='Password reset email sent.',e=>err.textContent=msg(e))};\n  out.onclick=()=>auth.signOut().then(()=>location.reload());\n  return new Promise(res=>{\n    let done=false;\n    auth.onAuthStateChanged(u=>{\n      if(u){box.hidden=true;out.hidden=false;Persist.user=u.email;\n        if(!done){done=true;res(firebase.firestore())}else Persist.setSync()}\n      else{box.hidden=false;out.hidden=true;if(done)location.reload()}\n    });\n  });\n}\n\n", 'INIT': '    const fc=window.FIREBASE_CONFIG;\n    if(fc&&fc.apiKey&&!window.firebase){\n      document.getElementById(\'view\').innerHTML=\'<div class="note warn"><b>Could not connect to the shared database.</b> Check the internet connection, then press Ctrl+F5. If it keeps happening, a firewall or browser extension may be blocking www.gstatic.com.</div>\';\n      const el=document.getElementById(\'sync\');if(el)el.innerHTML=\'<b>Not connected</b>\';\n      await new Promise(()=>{});\n    }\n    if(fc&&fc.apiKey&&window.firebase){this.db=await fbSignIn(fc);this.fb=true}\n    else{try{this.db=await window.claude.use(\'db\')}catch(e){this.db=null}}\n', 'DL': "  if(!dl){\n    try{const b=data instanceof Blob?data:new Blob([data],{type:'application/octet-stream'});\n      const u=URL.createObjectURL(b),a=document.createElement('a');a.href=u;a.download=filename;document.body.appendChild(a);a.click();a.remove();\n      setTimeout(()=>URL.revokeObjectURL(u),4000);return true}\n    catch(e){toast('Could not save the file.');return false}\n  }\n"}
p=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(p,encoding='utf-8').read()
if 'window.FIREBASE_CONFIG' in s:
    print(p+': already has the shared database, nothing to do'); sys.exit(0)
def rep(a,b):
    global s
    if s.count(a)!=1: sys.exit('Could not find this part of the app, so nothing was changed: '+a[:70])
    s=s.replace(a,b)
rep('<script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas',B['CFG']+'<script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas')
rep('<div class="sync" id="sync"></div></div></div>',B['LOGIN'])
rep('.sync b{color:#E3BA55;font-weight:600}\n','.sync b{color:#E3BA55;font-weight:600}\n'+B['CSS'])
rep('/* ---------------- persistence',B['FB']+'/* ---------------- persistence')
rep("    try{this.db=await window.claude.use('db')}catch(e){this.db=null}\n",B['INIT'])
rep("e&&e.code==='invalid_argument'?","e&&(e.code==='invalid_argument'||e.code==='permission-denied')?")
rep("e&&e.code==='quota_exceeded'?","e&&(e.code==='quota_exceeded'||e.code==='resource-exhausted')?")
rep("if(this.mode==='shared'){a='Shared database';","if(this.mode==='shared'){a=this.fb&&this.user?'Shared database ('+this.user+')':'Shared database';")
rep("'Staff, punches and slips are saved in this artifact’s shared database. Only people with editor access to the artifact can read or change them.'",
 "(Persist.fb?'Staff, punches and slips are saved in the office’s shared Firebase database. Every signed-in desktop sees the same data. Keep downloading a backup now and then.':'Staff, punches and slips are saved in this artifact’s shared database. Only people with editor access to the artifact can read or change them.')")
rep("  if(!dl){toast('Saving files is not available in this view. Open the artifact in claude.ai.');return false}\n",B['DL'])
# ---- Google Sheets sync on the website (Google sign-in + Sheets API) ----
GOOGLE_CLIENT_ID="622152453486-a2a5e4iiim4jgjk7lmldh1pqt69nhs9o.apps.googleusercontent.com"   # OAuth client ID from Google Cloud Console (not secret)
def opt(a,b):
    global s
    if s.count(a)==1: s=s.replace(a,b); return True
    return False
opt('window.FIREBASE_CONFIG={','window.GOOGLE_CLIENT_ID="'+GOOGLE_CLIENT_ID+'"; /* Google Sheets sync on the website: OAuth client ID */\nwindow.FIREBASE_CONFIG={')
opt('<script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js"></script>','<script src="https://accounts.google.com/gsi/client" async defer></script>\n<script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js"></script>')
opt("out.onclick=()=>auth.signOut().then(()=>location.reload());","out.onclick=()=>{try{sessionStorage.removeItem('gsTok')}catch(e){}auth.signOut().then(()=>location.reload())};")
opt("  if(c==='unavailable'||c==='not_in_manifest')return ", r"""  if(Persist.fb){
    if(c==='unavailable'||c==='not_in_manifest')return 'Google Sheets sync is not set up on this website yet. Meanwhile copy the rows from the sheet and paste them below, or download the sheet as CSV.';
    if(c==='gs_signin')return 'Press "Sync from Google Sheet" to sign in with Google.';
    if(c==='gs_popup')return 'The Google sign-in window was blocked. Allow pop-ups for this site, then press the button again.';
    if(c==='gs_noscript')return 'Could not load Google sign-in. Check the internet connection, then press Ctrl+F5.';
    if(c==='not_granted')return 'Google sign-in was cancelled or access was not allowed. Press the button again and allow access to Google Sheets.';
    if(c==='gs_denied')return 'This Google account cannot open the sheet. Share the sheet with it as Editor, or sign in with the account that owns the sheet.';
    if(c==='gs_notfound')return 'Sheet or tab not found. Check the sheet link and the tab name in Rules.';
    if(c==='gs_http')return 'Google Sheets said: '+((e&&e.message)||'error');
  }
  if(c==='unavailable'||c==='not_in_manifest')return """)
opt("const GSMON={", r"""/* ----- Website: Google Sheets through the person's own Google sign-in (replaces the Claude connector) ----- */
if(window.FIREBASE_CONFIG&&FIREBASE_CONFIG.apiKey){
  const GT={token:null,exp:0};
  try{const t=JSON.parse(sessionStorage.getItem('gsTok')||'null');if(t&&t.exp>Date.now()+60000){GT.token=t.token;GT.exp=t.exp}}catch(e){}
  const forget=()=>{GT.token=null;GT.exp=0;try{sessionStorage.removeItem('gsTok')}catch(e){}};
  const getTok=()=>{
    if(GT.token&&Date.now()<GT.exp-60000)return Promise.resolve(GT.token);
    if(!window.GOOGLE_CLIENT_ID)return Promise.reject({code:'unavailable'});
    const clicked=navigator.userActivation?navigator.userActivation.isActive:true;
    if(!clicked)return Promise.reject({code:'gs_signin'});
    if(!(window.google&&google.accounts&&google.accounts.oauth2))return Promise.reject({code:'gs_noscript'});
    return new Promise((res,rej)=>{
      google.accounts.oauth2.initTokenClient({client_id:GOOGLE_CLIENT_ID,scope:'https://www.googleapis.com/auth/spreadsheets',
        callback:r=>{if(!r||r.error||!r.access_token)return rej({code:'not_granted'});GT.token=r.access_token;GT.exp=Date.now()+(+r.expires_in||3600)*1000;try{sessionStorage.setItem('gsTok',JSON.stringify(GT))}catch(e){}res(GT.token)},
        error_callback:e=>rej({code:(e&&e.type)==='popup_failed_to_open'?'gs_popup':'not_granted'})}).requestAccessToken();
    });
  };
  const API='https://sheets.googleapis.com/v4/spreadsheets/',enc=encodeURIComponent;
  const req=async(method,url,body,again)=>{
    const tok=await getTok();
    const r=await fetch(url,{method,headers:body?{Authorization:'Bearer '+tok,'Content-Type':'application/json'}:{Authorization:'Bearer '+tok},body:body?JSON.stringify(body):undefined});
    let j=null;try{j=await r.json()}catch(e){}
    if(r.status===401){forget();if(!again)return req(method,url,body,true);throw {code:'gs_signin'}}
    if(!r.ok)throw {code:r.status===403?'gs_denied':r.status===404?'gs_notfound':'gs_http',message:(j&&j.error&&j.error.message)||('HTTP '+r.status)};
    return j||{};
  };
  GS.call=async function(tool,i){
    const id=enc(i.spreadsheetId||'');
    if(tool==='get_values')return req('GET',API+id+'/values/'+enc(i.range));
    if(tool==='update_values')return req('PUT',API+id+'/values/'+enc(i.range)+'?valueInputOption=USER_ENTERED',{range:i.range,majorDimension:'ROWS',values:i.values});
    if(tool==='append_values')return req('POST',API+id+'/values/'+enc(i.range)+':append?valueInputOption=USER_ENTERED&insertDataOption=INSERT_ROWS',{values:i.values});
    if(tool==='get_spreadsheet')return req('GET',API+id+'?fields='+enc((i.fields||[]).join(',')||'sheets.properties'));
    if(tool==='update_spreadsheet')return req('POST',API+id+':batchUpdate',{requests:i.requests});
    throw {code:'gs_http',message:'Unsupported action: '+tool};
  };
}
const GSMON={""")
open(p,'w',encoding='utf-8').write(s)
print(p+': shared database added')
