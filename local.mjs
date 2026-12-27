import worker from './public/_worker.js';
let body='';
process.stdin.setEncoding('utf8');
for await(const chunk of process.stdin) body+=chunk;
const origin='http://127.0.0.1:8876';
const request=new Request(origin+'/api',{method:'POST',headers:{origin,'Content-Type':'application/json'},body});
const result=await worker.fetch(request,{DEEPSEEK_API_KEY:process.env.DEEPSEEK_API_KEY});
process.stdout.write(await result.text()+result.status);
