# 🏠 AI-Powered Roommate Matching System - React Frontend

A modern, beautiful React frontend for the AI-Powered Roommate Matching System, built with Next.js 14, TypeScript, Tailwind CSS, and shadcn/ui.

## ✨ Features

### 🎨 Modern UI/UX
- **Responsive Design** - Works perfectly on desktop, tablet, and mobile
- **Beautiful Components** - Built with shadcn/ui for consistent, accessible design
- **Smooth Animations** - Subtle transitions and loading states
- **Dark/Light Mode Ready** - Easy to implement theme switching

### 🎤 Voice Survey Interface
- **Interactive Forms** - Clean, intuitive form design with validation
- **Personality Trait Selection** - Clickable badges for easy selection
- **Preference Sliders** - Visual progress bars for preference ratings
- **Real-time Validation** - Instant feedback on form inputs

### 💕 Match Results Display
- **Compatibility Cards** - Beautiful cards showing match details
- **Progress Indicators** - Visual compatibility breakdown
- **Personality Badges** - Easy-to-scan personality traits
- **Action Buttons** - Clear accept/decline functionality

### 📊 Admin Dashboard
- **Statistics Cards** - Key metrics at a glance
- **User Management** - View and manage user profiles
- **Match Analytics** - Track matching success rates
- **Real-time Updates** - Refresh data with one click

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ 
- npm or yarn
- FastAPI backend running on `http://localhost:8000`

### Installation

1. **Navigate to the frontend directory**
   ```bash
   cd frontend-react
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start the development server**
   ```bash
   npm run dev
   ```

4. **Open your browser**
   - Navigate to `http://localhost:3000`
   - The app will automatically check backend connectivity

## 🛠️ Development

### Available Scripts

```bash
# Development server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Lint code
npm run lint

# Type checking
npm run type-check
```

### Project Structure

```
frontend-react/
├── src/
│   ├── app/                    # Next.js app directory
│   │   ├── layout.tsx         # Root layout with Toaster
│   │   ├── page.tsx           # Main page with navigation
│   │   └── globals.css        # Global styles
│   ├── components/            # React components
│   │   ├── ui/               # shadcn/ui components
│   │   ├── VoiceSurvey.tsx   # Voice survey form
│   │   ├── MatchResults.tsx  # Match display and management
│   │   ├── AdminDashboard.tsx # Admin analytics
│   │   └── About.tsx         # About page
│   └── lib/                  # Utilities and API
│       ├── api.ts            # API client and types
│       └── utils.ts          # Utility functions
├── public/                   # Static assets
├── components.json          # shadcn/ui configuration
├── tailwind.config.ts       # Tailwind CSS configuration
└── package.json             # Dependencies and scripts
```

## 🎯 Usage Guide

### 1. Create Your Profile
1. Navigate to the **"Voice Survey"** tab
2. Fill in your basic information (name, age, occupation)
3. Select your personality traits by clicking the badges
4. Rate your living preferences using the sliders
5. Add an optional bio
6. Click **"Create Profile"** and save your User ID

### 2. Find Matches
1. Go to the **"Find Matches"** tab
2. Enter your **User ID**
3. Click **"Find Matches"**
4. Review your matches and compatibility scores
5. Accept or decline matches as needed

### 3. Admin Dashboard
1. Navigate to the **"Admin Dashboard"** tab
2. View system statistics and user analytics
3. Click **"Refresh Data"** to update information
4. Monitor user registrations and match success rates

## 🎨 Design System

### Color Palette
- **Primary**: Pink (#FF6B9D) - Women-focused design
- **Secondary**: Cyan (#4ECDC4) - Complementary accent
- **Success**: Green (#96CEB4) - Positive actions
- **Warning**: Yellow (#FFEAA7) - Cautions
- **Error**: Red (#FF6B6B) - Errors

### Typography
- **Font**: Inter - Clean, modern, highly readable
- **Weights**: Regular (400), Medium (500), Semibold (600), Bold (700)

### Components
- **Cards**: Clean, elevated design with subtle shadows
- **Buttons**: Consistent styling with hover states
- **Forms**: Accessible inputs with validation
- **Badges**: Colorful personality trait indicators
- **Progress Bars**: Visual preference and compatibility indicators

## 🔧 Configuration

### Environment Variables
Create a `.env.local` file in the root directory:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### API Configuration
Edit `src/lib/api.ts` to modify:
- API base URL
- Request headers
- Error handling
- Response types

### Styling Customization
- **Colors**: Modify `tailwind.config.ts`
- **Components**: Edit shadcn/ui components in `src/components/ui/`
- **Global Styles**: Update `src/app/globals.css`

## 🧪 Testing

### Manual Testing
1. **Create multiple profiles** with different preferences
2. **Test match generation** between different users
3. **Verify admin dashboard** with various data scenarios
4. **Check responsive design** on different screen sizes

### API Integration Testing
- **Backend connectivity** check on app startup
- **Error handling** for API failures
- **Data validation** for user inputs
- **Toast notifications** for user feedback

## 🚀 Deployment

### Local Development
```bash
# Terminal 1: Start backend
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2: Start frontend
cd frontend-react
npm run dev
```

### Production Deployment
1. **Build the application**
   ```bash
   npm run build
   ```

2. **Deploy to Vercel**
   ```bash
   npm install -g vercel
   vercel
   ```

3. **Set environment variables** in your deployment platform
4. **Update API base URL** for production

### Docker Deployment
```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
COPY . .
RUN npm run build
EXPOSE 3000
CMD ["npm", "start"]
```

## 🔐 Security Considerations

- **API key authentication** for admin access
- **Input validation** on all forms
- **Error handling** without exposing sensitive data
- **HTTPS enforcement** in production
- **CORS configuration** for API access

## 📈 Performance Optimization

- **Code splitting** with Next.js
- **Image optimization** with Next.js Image component
- **Lazy loading** of components
- **Efficient API calls** with proper caching
- **Minimal bundle size** with tree shaking

## 🤝 Contributing

1. **Fork the repository**
2. **Create a feature branch**
3. **Add tests** for new functionality
4. **Ensure UI consistency** with existing design
5. **Submit a pull request**

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Check the **"About"** section in the app
- Review the backend API documentation
- Create an issue in the repository

---

**Built with ❤️ for women's co-living spaces**

*Powered by Next.js 14 + React + TypeScript + Tailwind CSS + shadcn/ui*
