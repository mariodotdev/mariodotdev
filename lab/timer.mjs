import { hrtime } from 'node:process';

const samples = [];
function sample() {
  const start = hrtime.bigint();
  setTimeout(() => {
    samples.push(hrtime.bigint() - start);
    if (samples.length < 1024) sample();
    else console.log('elapsed_ns\n' + samples.join('\n'));
  }, 1);
}
sample();
