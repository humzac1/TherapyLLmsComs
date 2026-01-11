# Quick Reference Guide - Chat-Enhanced Workflow

## 🚀 Quick Start (30 seconds)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set API key
export OPENAI_API_KEY="your-key-here"

# 3. Start server
python app.py

# 4. Open browser
http://localhost:5000
```

## 📋 Workflow Summary

```
1. Upload PDF → 2. Chat with Patient → 3. Get Summary
   (30-60s)         (5-15 min)            (30-60s)
```

## 🎯 Key Features

| Feature | Description |
|---------|-------------|
| **System 1** | Initial therapy session analysis |
| **💬 Chat** | Interactive follow-up conversation |
| **System 2** | Comprehensive clinical summary |
| **Context** | Chat agent knows System 1 results |
| **History** | All outputs saved and viewable |

## 📁 Important Files

| File | Purpose |
|------|---------|
| `app.py` | Web server (run this) |
| `chat_agent.py` | Chat functionality |
| `config.py` | All agent prompts |
| `templates/index.html` | UI template |
| `static/js/main.js` | Frontend logic |

## 🔧 Configuration

### Change AI Model
```python
# In config.py
OPENAI_MODEL = "gpt-4-turbo-preview"  # Default
OPENAI_MODEL = "gpt-3.5-turbo"        # Cheaper
```

### Adjust Chat Behavior
```python
# In chat_agent.py, line 29
self.system_prompt = """
  Your custom therapeutic prompt here...
"""
```

## 🌐 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/upload` | POST | Upload PDF, run System 1 |
| `/chat/send` | POST | Send chat message |
| `/chat/complete` | POST | Finish chat, run System 2 |
| `/download/<system>` | GET | Download outputs |

## 💬 Chat Tips

### For Patients
- ✅ Be honest about feelings
- ✅ Ask clarifying questions
- ✅ Take your time
- ✅ Press Enter to send

### For Therapists
- ✅ Review all three tabs
- ✅ Note patterns across outputs
- ✅ Use chat for clarification
- ✅ Download for records

## 📊 Typical Session

| Stage | Duration | API Calls | Cost |
|-------|----------|-----------|------|
| System 1 | 30-60s | 5 | $0.10-0.30 |
| Chat | 5-15min | 5-10 | $0.10-0.40 |
| System 2 | 30-60s | 5 | $0.10-0.30 |
| **Total** | **3-5min** | **15-20** | **$0.30-1.00** |

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| Chat not appearing | Check browser console, verify System 1 completed |
| Messages not sending | Check API key, verify session_id |
| System 2 fails | Ensure chat has messages, check server logs |
| Slow responses | Check internet, verify OpenAI API status |

## 📖 Documentation

| Document | Purpose |
|----------|---------|
| `README.md` | Complete overview |
| `CHAT_QUICK_START.md` | User guide for chat feature |
| `CHAT_WORKFLOW.md` | Technical architecture |
| `IMPLEMENTATION_SUMMARY.md` | Development details |
| `WORKFLOW_DIAGRAM.md` | Visual diagrams |

## 🔒 Security Checklist

- [ ] Set strong SECRET_KEY in production
- [ ] Use HTTPS for production
- [ ] Add user authentication
- [ ] Implement session timeouts
- [ ] Never commit .env file
- [ ] Rotate API keys regularly

## 📈 Performance Tips

- Use GPT-3.5-turbo for chat (faster, cheaper)
- Cache System 1 results when possible
- Implement session cleanup
- Monitor API usage dashboard
- Set appropriate max_tokens

## 🎨 Customization

### Change Chat Greeting
```python
# In static/js/main.js, showChatInterface()
addAssistantMessage("Your custom greeting here");
```

### Modify UI Colors
```css
/* In static/css/style.css */
:root {
  --primary: #6366f1;  /* Change this */
}
```

### Adjust Response Length
```python
# In config.py
MAX_TOKENS = 4000  # Increase or decrease
```

## 🚨 Common Errors

### "No API key provided"
```bash
# Solution:
export OPENAI_API_KEY="sk-..."
```

### "Session not found"
```bash
# Solution: Server restarted, upload PDF again
```

### "Rate limit exceeded"
```bash
# Solution: Wait 60 seconds, try again
```

## 📞 Support

| Issue Type | Resource |
|------------|----------|
| Setup | `CHAT_QUICK_START.md` |
| Technical | `CHAT_WORKFLOW.md` |
| API | OpenAI documentation |
| Bugs | Check server logs |

## ✅ Testing Checklist

- [ ] PDF uploads successfully
- [ ] System 1 completes and shows output
- [ ] Chat interface appears
- [ ] Messages send and receive
- [ ] Enter key works
- [ ] Complete button triggers System 2
- [ ] All three tabs show content
- [ ] Download buttons work
- [ ] Reset button clears everything

## 🎯 Best Practices

1. **Start Simple**: Test with sample PDF first
2. **Review Prompts**: Customize for your use case
3. **Monitor Costs**: Track API usage
4. **Iterate**: Refine based on feedback
5. **Document**: Keep notes on what works

## 🔄 Workflow States

```
IDLE → UPLOADING → ANALYZING → CHATTING → COMPLETING → DONE
```

## 💾 Data Storage

| Data | Location | Persistence |
|------|----------|-------------|
| Sessions | Memory | Until restart |
| Outputs | `outputs/` folder | Permanent |
| Uploads | `uploads/` folder | Permanent |

## 🌟 Pro Tips

1. **Conversation Length**: 5-10 exchanges is ideal
2. **Message Quality**: Open-ended questions work best
3. **Timing**: Don't rush the chat, let it flow naturally
4. **Review**: Always check all three output tabs
5. **Download**: Save important sessions for records

## 🔗 Quick Links

- [OpenAI Platform](https://platform.openai.com)
- [Flask Documentation](https://flask.palletsprojects.com)
- [Project GitHub](#) (add your repo)

---

**Version**: 1.0.0  
**Last Updated**: January 11, 2026  
**Status**: ✅ Production Ready

