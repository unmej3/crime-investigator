# 🚀 Quick Start Guide

## Step 1: Clone/Download Agents

Download the `crime-investigator` folder.

## Step 2: Install Dependencies

```bash
cd crime-investigator
pip install -r requirements.txt
```

## Step 3: Configure API Key

```bash
# Option 1: Set environment variable
export GOOGLE_API_KEY="your-key-here"

# Option 2: Create .env file
cp .env.example .env
# Edit .env and add your API key
```

## Step 4: Start ADK Web UI

```bash
adk web
```

Output:
```
🚀 ADK Web UI started
📍 Open: http://localhost:8000
```

## Step 5: Use Web UI

1. Open http://localhost:8000 in browser
2. Select "crime_investigator" from dropdown
3. Enter incident details
4. View real-time responses
5. Check DEBUG logs for tracing

## Example Inputs

### Example 1: Harassment
```
I was being followed by a man near Dadar Railway Station around 8:30 PM. 
He kept staring at me and tried to talk to me multiple times. 
I felt very unsafe. He was wearing a black jacket and appeared to be around 30 years old.
```

### Example 2: Stalking
```
A man has been following me from college to home for the past week. 
He takes the same routes and waits at the bus stop. 
I'm scared. What should I do?
```

### Example 3: Assault Threat
```
Someone sent me threatening messages on my phone. 
They threatened to come to my home address. 
I'm terrified and don't know what to do.
```

## Understanding Outputs

The system will provide:

1. **Incident Analysis**: Crime type, location, urgency
2. **Danger Assessment**: Risk score and recommendations
3. **Police Information**: Nearest stations and helplines
4. **Evidence**: Items collected for investigation
5. **Suspect Profile**: Description and confidence level
6. **Legal Guidance**: Applicable laws and rights
7. **Next Steps**: Approval for submission

## Debugging

Check logs for detailed tracing:

```bash
tail -f logs/investigation_*.log
```

## Troubleshooting

### "No agents found"
- Make sure you're in `crime-investigator` folder
- Run `adk web` from this directory

### "API Key Error"
- Set GOOGLE_API_KEY environment variable
- Check .env file permissions

### "Connection refused on port 8000"
- Port might be in use
- Kill existing process: `lsof -ti:8000 | xargs kill`

## Next Steps

1. Test with different scenarios
2. Review debug logs
3. Understand agent workflows
4. Deploy to Kaggle
5. Submit to capstone!

## Support

- [ADK Docs](https://google.github.io/adk-docs/)
- [Gemini API](https://ai.google.dev/gemini-api/)
