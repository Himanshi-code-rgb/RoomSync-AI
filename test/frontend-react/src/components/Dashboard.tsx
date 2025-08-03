"use client";

import { useState, useEffect } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { ThemeToggle } from "@/components/theme-toggle";
import VoiceSurvey from "./VoiceSurvey";
import MatchResults from "./MatchResults";
import AdminDashboard from "./AdminDashboard";
import About from "./About";
import { AuthProvider, useAuth } from "./AuthProvider";
import { apiClient } from "@/lib/api";
import { 
  Mic, 
  Heart, 
  BarChart3, 
  Info, 
  User, 
  LogOut, 
  Settings,
  Home,
  Users,
  MessageSquare
} from "lucide-react";

function DashboardContent() {
  const { user, logout, isAuthenticated } = useAuth();
  const [activeTab, setActiveTab] = useState("voice-survey");
  const [surveyCompleted, setSurveyCompleted] = useState(false);
  const [isCheckingProfile, setIsCheckingProfile] = useState(true);

  const handleLogout = () => {
    console.log("Logout button clicked");
    logout();
    // Reset survey state on logout
    setSurveyCompleted(false);
    setActiveTab("voice-survey");
    setIsCheckingProfile(true);
  };

  // Check if user already has a profile when they login
  useEffect(() => {
    const checkUserProfile = async () => {
      if (user?.id && isCheckingProfile) {
        try {
          const userProfile = await apiClient.getUser(user.id.toString());
          // If user has preference data, consider survey completed
          if (userProfile && (userProfile.sleep_time || userProfile.social_level || 
              userProfile.work_hours || userProfile.cleanliness || userProfile.pets)) {
            setSurveyCompleted(true);
            setActiveTab("matches");
          }
        } catch (error) {
          // If error, assume no profile exists
          console.log("No existing profile found");
        } finally {
          setIsCheckingProfile(false);
        }
      } else if (!user) {
        setIsCheckingProfile(false);
      }
    };

    checkUserProfile();
  }, [user, isCheckingProfile]);

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <header className="border-b bg-card/50 backdrop-blur supports-[backdrop-filter]:bg-card/50 relative z-50">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <div className="flex items-center space-x-2">
                <Home className="h-6 w-6 text-primary" />
                <h1 className="text-xl font-bold bg-gradient-to-r from-primary to-primary/70 bg-clip-text text-transparent">
                  Roommate Match
                </h1>
              </div>
            </div>
            
            <div className="flex items-center space-x-4">
              {isAuthenticated ? (
                <>
                  <div className="flex items-center space-x-2 text-sm text-muted-foreground">
                    <User className="h-4 w-4" />
                    <span>Welcome, {user?.name || user?.email}</span>
                  </div>
                  <Button 
                    variant="outline" 
                    size="sm" 
                    onClick={handleLogout}
                    className="cursor-pointer hover:bg-accent transition-all duration-200 hover:scale-105 active:scale-95 hover:shadow-md"
                    type="button"
                  >
                    <LogOut className="h-4 w-4 mr-2 transition-transform duration-200 group-hover:rotate-12" />
                    Logout
                  </Button>
                </>
              ) : (
                <div className="flex items-center space-x-2">
                  <Users className="h-4 w-4 text-muted-foreground" />
                  <span className="text-sm text-muted-foreground">Please log in</span>
                </div>
              )}
              <ThemeToggle />
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8 relative z-10">
        {!isAuthenticated ? (
          <div className="flex items-center justify-center min-h-[60vh]">
            <Card className="w-full max-w-md">
              <CardHeader className="text-center">
                <CardTitle className="text-2xl font-bold">Welcome to Roommate Match</CardTitle>
                <CardDescription>
                  Please log in to access the roommate matching system
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="grid grid-cols-1 gap-4">
                  <div className="flex items-center space-x-3 p-3 rounded-lg border bg-card">
                    <Mic className="h-5 w-5 text-primary" />
                    <div>
                      <h3 className="font-medium">Voice Survey</h3>
                      <p className="text-sm text-muted-foreground">Complete your profile using AI voice</p>
                    </div>
                  </div>
                  <div className="flex items-center space-x-3 p-3 rounded-lg border bg-card">
                    <Heart className="h-5 w-5 text-primary" />
                    <div>
                      <h3 className="font-medium">Find Matches</h3>
                      <p className="text-sm text-muted-foreground">Discover compatible roommates</p>
                    </div>
                  </div>
                  <div className="flex items-center space-x-3 p-3 rounded-lg border bg-card">
                    <BarChart3 className="h-5 w-5 text-primary" />
                    <div>
                      <h3 className="font-medium">Admin Dashboard</h3>
                      <p className="text-sm text-muted-foreground">View system statistics</p>
                    </div>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        ) : (
          <div className="space-y-6">
            {/* Loading state while checking profile */}
            {isCheckingProfile ? (
              <div className="flex items-center justify-center min-h-[40vh]">
                <Card className="w-full max-w-md">
                  <CardContent className="p-8 text-center">
                    <div className="w-16 h-16 bg-gradient-to-r from-primary to-primary/70 rounded-full flex items-center justify-center mx-auto mb-4">
                      <div className="w-8 h-8 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                    </div>
                    <CardTitle className="text-xl font-semibold mb-2">
                      Loading Your Profile
                    </CardTitle>
                    <CardDescription>
                      Checking your survey completion status...
                    </CardDescription>
                  </CardContent>
                </Card>
              </div>
            ) : (
              <>
                {/* Welcome Section */}
                <div className="text-center space-y-2">
                  <h2 className="text-3xl font-bold tracking-tight">
                    Welcome back, {user?.name || user?.email}!
                  </h2>
                  <p className="text-muted-foreground">
                    Ready to find your perfect roommate? Let's get started.
                  </p>
                  {surveyCompleted && (
                    <div className="flex justify-center mt-4">
                      <Button
                        variant="outline"
                        size="sm"
                        onClick={() => {
                          setSurveyCompleted(false);
                          setActiveTab("voice-survey");
                        }}
                        className="flex items-center space-x-2 transition-all duration-200 hover:scale-105 active:scale-95 hover:shadow-md"
                      >
                        <Mic className="h-4 w-4 transition-transform duration-200 group-hover:scale-110" />
                        <span>Retake Voice Survey</span>
                      </Button>
                    </div>
                  )}
                </div>

            {/* Navigation Tabs */}
            <Tabs value={activeTab} onValueChange={setActiveTab} className="space-y-6">
              <TabsList className={`grid w-full ${surveyCompleted ? 'grid-cols-3' : 'grid-cols-4'} shadow-lg`}>
                {!surveyCompleted && (
                  <TabsTrigger 
                    value="voice-survey" 
                    className="flex items-center space-x-2 transition-all duration-200 hover:scale-105 data-[state=active]:scale-105"
                  >
                    <Mic className="h-4 w-4 transition-transform duration-200 group-hover:scale-110" />
                    <span className="hidden sm:inline">Voice Survey</span>
                  </TabsTrigger>
                )}
                <TabsTrigger 
                  value="matches" 
                  className="flex items-center space-x-2 transition-all duration-200 hover:scale-105 data-[state=active]:scale-105"
                >
                  <Heart className="h-4 w-4 transition-transform duration-200 group-hover:scale-110" />
                  <span className="hidden sm:inline">Find Matches</span>
                </TabsTrigger>
                <TabsTrigger 
                  value="admin" 
                  className="flex items-center space-x-2 transition-all duration-200 hover:scale-105 data-[state=active]:scale-105"
                >
                  <BarChart3 className="h-4 w-4 transition-transform duration-200 group-hover:scale-110" />
                  <span className="hidden sm:inline">Admin</span>
                </TabsTrigger>
                <TabsTrigger 
                  value="about" 
                  className="flex items-center space-x-2 transition-all duration-200 hover:scale-105 data-[state=active]:scale-105"
                >
                  <Info className="h-4 w-4 transition-transform duration-200 group-hover:scale-110" />
                  <span className="hidden sm:inline">About</span>
                </TabsTrigger>
              </TabsList>

              {!surveyCompleted && (
                <TabsContent value="voice-survey" className="space-y-4">
                  <Card>
                    <CardHeader>
                      <CardTitle className="flex items-center space-x-2">
                        <Mic className="h-5 w-5" />
                        <span>AI Voice Survey</span>
                      </CardTitle>
                      <CardDescription>
                        Complete your roommate profile using our AI-powered voice survey
                      </CardDescription>
                    </CardHeader>
                    <CardContent>
                      <VoiceSurvey onSurveyComplete={() => {
                        setSurveyCompleted(true);
                        setActiveTab("matches");
                      }} />
                    </CardContent>
                  </Card>
                </TabsContent>
              )}

              <TabsContent value="matches" className="space-y-4">
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center space-x-2">
                      <Heart className="h-5 w-5" />
                      <span>Find Your Perfect Match</span>
                    </CardTitle>
                    <CardDescription>
                      Discover compatible roommates based on your preferences
                    </CardDescription>
                  </CardHeader>
                  <CardContent>
                    <MatchResults />
                  </CardContent>
                </Card>
              </TabsContent>

              <TabsContent value="admin" className="space-y-4">
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center space-x-2">
                      <BarChart3 className="h-5 w-5" />
                      <span>Admin Dashboard</span>
                    </CardTitle>
                    <CardDescription>
                      View system statistics and manage user data
                    </CardDescription>
                  </CardHeader>
                  <CardContent>
                    <AdminDashboard />
                  </CardContent>
                </Card>
              </TabsContent>

              <TabsContent value="about" className="space-y-4">
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center space-x-2">
                      <Info className="h-5 w-5" />
                      <span>About Roommate Match</span>
                    </CardTitle>
                    <CardDescription>
                      Learn more about our AI-powered roommate matching system
                    </CardDescription>
                  </CardHeader>
                  <CardContent>
                    <About />
                  </CardContent>
                </Card>
              </TabsContent>
            </Tabs>
              </>
            )}
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="border-t bg-card/50 backdrop-blur supports-[backdrop-filter]:bg-card/50">
        <div className="container mx-auto px-4 py-6">
          <div className="flex flex-col items-center space-y-4 text-center">
            <div className="flex items-center space-x-2">
              <MessageSquare className="h-4 w-4 text-primary" />
              <span className="text-sm font-medium">Built with ❤️ for women's co-living spaces</span>
            </div>
            <p className="text-xs text-muted-foreground">
              Powered by Next.js + shadcn/ui + AI
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
}

export function Dashboard() {
  return (
    <AuthProvider>
      <DashboardContent />
    </AuthProvider>
  );
} 