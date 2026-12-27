// Browser rendering is intentionally delegated to NexAgentAI's in-app make_motion_video tool.
// This file remains only to give old commands a clear failure instead of launching system Chrome.
console.error('Direct browser renderer disabled. Use NexAgentAI make_motion_video with a workspace HTML page exposing window.__setTime(t).');
process.exit(2);
