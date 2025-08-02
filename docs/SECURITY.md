# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability in CodePulse Monitor, please report it responsibly:

### What to Report
- Security vulnerabilities in the application code
- Issues with file system access or permissions
- Process management security concerns
- Any potential code execution vulnerabilities

### How to Report
1. **Do not** create a public issue for security vulnerabilities
2. Contact the maintainers directly via email or private message
3. Provide detailed information about the vulnerability
4. Include steps to reproduce if possible

### Response Time
- Initial response: Within 48 hours
- Status updates: Weekly until resolved
- Fix timeline: Varies based on severity

### Security Considerations

#### File System Access
- CodePulse Monitor monitors and executes Python scripts
- Only add scripts from trusted sources
- Be cautious when monitoring directories with untrusted content

#### Process Management
- The application can start, stop, and restart Python processes
- Scripts run with the same permissions as the CodePulse Monitor application
- Monitor resource usage to prevent system overload

#### Console Management
- Console window creation uses Windows API calls
- Process creation flags are used to control console visibility
- Ensure proper cleanup of child processes

### Best Practices
- Run CodePulse Monitor with minimal necessary permissions
- Regularly review monitored scripts for changes
- Keep Python interpreter and dependencies updated
- Monitor system resources when running multiple scripts

---

*Security is important to us. Please report vulnerabilities responsibly.*
