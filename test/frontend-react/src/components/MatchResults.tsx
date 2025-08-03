"use client";

import { useState, useEffect } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Progress } from "@/components/ui/progress";
import { Avatar, AvatarFallback } from "@/components/ui/avatar";
import { Heart, Search, Check, X, User, Info } from "lucide-react";
import { apiClient, Match } from "@/lib/api";
import { toast } from "sonner";
import { useAuth } from "./AuthProvider";
import {
  Tooltip,
  TooltipContent,
  TooltipProvider,
  TooltipTrigger,
} from "@/components/ui/tooltip";

export default function MatchResults() {
  const { user } = useAuth();
  const [matches, setMatches] = useState<Match[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [hasSearched, setHasSearched] = useState(false);

  // Auto-search for matches when user is logged in
  useEffect(() => {
    if (user?.id && !hasSearched) {
      findMatches();
    }
  }, [user?.id]);

  const findMatches = async () => {
    if (!user?.id) {
      toast.error("Please log in to find matches");
      return;
    }

    setIsLoading(true);
    try {
      const results = await apiClient.findMatches(user.id.toString());
      setMatches(results);
      setHasSearched(true);
      if (results.length === 0) {
        toast.info("No matches found for you yet. Try creating a profile first!");
      } else {
        toast.success(`Found ${results.length} potential matches!`);
      }
    } catch (error) {
      toast.error("Failed to find matches. Please try again later.");
      console.error("Error finding matches:", error);
    } finally {
      setIsLoading(false);
    }
  };

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString();
  };

  const handleAcceptMatch = async (matchId: number | undefined) => {
    if (!matchId) {
      toast.error("Invalid match ID");
      return;
    }
    try {
      await apiClient.acceptMatch(matchId.toString());
      toast.success("Match accepted!");
      // Refresh matches
      findMatches();
    } catch (error) {
      toast.error("Failed to accept match");
      console.error("Error accepting match:", error);
    }
  };

  const handleDeclineMatch = async (matchId: number | undefined) => {
    if (!matchId) {
      toast.error("Invalid match ID");
      return;
    }
    try {
      await apiClient.declineMatch(matchId.toString());
      toast.success("Match declined");
      // Refresh matches
      findMatches();
    } catch (error) {
      toast.error("Failed to decline match");
      console.error("Error declining match:", error);
    }
  };

  const getCompatibilityColor = (score: number) => {
    if (score >= 80) return "text-green-600";
    if (score >= 60) return "text-yellow-600";
    return "text-red-600";
  };

  const getCompatibilityLabel = (score: number) => {
    if (score >= 80) return "Excellent Match";
    if (score >= 60) return "Good Match";
    return "Fair Match";
  };

  return (
    <TooltipProvider>
      <div className="max-w-6xl mx-auto space-y-6">
        {/* Search Section */}
        <Card className="shadow-lg border-0 bg-card/50 backdrop-blur-sm">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Heart className="h-5 w-5 animate-pulse" />
              Find Your Matches
            </CardTitle>
            <CardDescription>
              Enter your User ID to find compatible roommates
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="flex gap-4 items-center">
              <div className="flex-1">
                <p className="text-sm text-muted-foreground">
                  {user ? `Searching for matches for ${user.name} (ID: ${user.id})` : "Please log in to find matches"}
                </p>
              </div>
              <div className="flex items-center">
                <Button
                  onClick={findMatches}
                  disabled={isLoading || !user?.id}
                  className="flex items-center gap-2 transition-all duration-200 hover:scale-105 active:scale-95 hover:shadow-lg"
                >
                  {isLoading ? (
                    <>
                      <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white" />
                      Searching...
                    </>
                  ) : (
                    <>
                      <Search className="h-4 w-4" />
                      Find My Matches
                    </>
                  )}
                </Button>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Loading Animation */}
        {isLoading && (
          <div className="flex justify-center items-center py-12">
            <div className="relative">
              <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-primary"></div>
              <div className="absolute inset-0 rounded-full border-2 border-primary/20 animate-ping"></div>
            </div>
            <div className="ml-4">
              <div className="h-4 bg-gray-200 rounded-full w-32 animate-pulse"></div>
              <div className="h-3 bg-gray-200 rounded-full w-24 animate-pulse mt-2"></div>
            </div>
          </div>
        )}

        {/* Results Section */}
        {hasSearched && !isLoading && (
          <div className="space-y-4 animate-in slide-in-from-bottom-4 duration-500">
            <div className="text-center">
              <h3 className="text-xl font-semibold animate-in fade-in duration-700">
                {matches.length > 0 ? `Found ${matches.length} Potential Matches` : "No Matches Found"}
              </h3>
              {matches.length === 0 && (
                <p className="text-muted-foreground mt-2 animate-in fade-in duration-700 delay-200">
                  No matches found yet. Try creating a profile in the Voice Survey section first!
                </p>
              )}
            </div>

            <div className="grid gap-6">
              {matches.map((match, index) => (
                <Card 
                  key={match.id || `match-${index}`} 
                  className="overflow-hidden shadow-lg border-0 bg-card/50 backdrop-blur-sm transition-all duration-300 hover:shadow-xl hover:scale-[1.02] animate-in slide-in-from-bottom-4 duration-500"
                  style={{ animationDelay: `${index * 100}ms` }}
                >
                  <CardHeader className="bg-gradient-to-r from-card to-card/80">
                    <div className="flex items-center justify-between">
                      <div className="flex items-center gap-4">
                        <Avatar className="h-12 w-12 transition-transform duration-200 hover:scale-110">
                          <AvatarFallback className="bg-pink-100 text-pink-600">
                            <User className="h-6 w-6" />
                          </AvatarFallback>
                        </Avatar>
                        <div>
                          <CardTitle className="text-lg">
                            Match with {match.matched_user?.name || 'Unknown User'}
                          </CardTitle>
                          <CardDescription>
                            {match.matched_user?.social_level ? `${match.matched_user.social_level} • ` : ''}
                            {match.matched_user?.sleep_time ? `${match.matched_user.sleep_time} sleeper` : 'Profile incomplete'}
                          </CardDescription>
                        </div>
                      </div>
                      <div className="text-right">
                        <Tooltip>
                          <TooltipTrigger asChild>
                            <div className={`text-2xl font-bold ${getCompatibilityColor(match.compatibility_score)} cursor-help transition-all duration-200 hover:scale-110`}>
                              {match.compatibility_score.toFixed(1)}%
                            </div>
                          </TooltipTrigger>
                          <TooltipContent>
                            <p>Compatibility Score based on preferences</p>
                          </TooltipContent>
                        </Tooltip>
                        <div className="text-sm text-muted-foreground">
                          {getCompatibilityLabel(match.compatibility_score)}
                        </div>
                      </div>
                    </div>
                  </CardHeader>
                  <CardContent className="p-6">
                    {/* Compatibility Breakdown */}
                    <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
                      <div className="space-y-2">
                        <div className="flex items-center justify-between">
                          <span className="text-sm">Social</span>
                          <span className="text-sm font-medium">
                            {match.social_compatibility !== null && match.social_compatibility !== undefined 
                              ? `${(match.social_compatibility * 100).toFixed(1)}%` 
                              : 'N/A'}
                          </span>
                        </div>
                        <Progress 
                          value={match.social_compatibility !== null && match.social_compatibility !== undefined ? match.social_compatibility * 100 : 0} 
                          className="h-2 transition-all duration-1000 ease-out" 
                        />
                      </div>
                      <div className="space-y-2">
                        <div className="flex items-center justify-between">
                          <span className="text-sm">Sleep</span>
                          <span className="text-sm font-medium">
                            {match.sleep_compatibility !== null && match.sleep_compatibility !== undefined 
                              ? `${(match.sleep_compatibility * 100).toFixed(1)}%` 
                              : 'N/A'}
                          </span>
                        </div>
                        <Progress 
                          value={match.sleep_compatibility !== null && match.sleep_compatibility !== undefined ? match.sleep_compatibility * 100 : 0} 
                          className="h-2 transition-all duration-1000 ease-out delay-200" 
                        />
                      </div>
                      <div className="space-y-2">
                        <div className="flex items-center justify-between">
                          <span className="text-sm">Cleanliness</span>
                          <span className="text-sm font-medium">
                            {match.cleanliness_compatibility !== null && match.cleanliness_compatibility !== undefined 
                              ? `${(match.cleanliness_compatibility * 100).toFixed(1)}%` 
                              : 'N/A'}
                          </span>
                        </div>
                        <Progress 
                          value={match.cleanliness_compatibility !== null && match.cleanliness_compatibility !== undefined ? match.cleanliness_compatibility * 100 : 0} 
                          className="h-2 transition-all duration-1000 ease-out delay-400" 
                        />
                      </div>
                    </div>

                    {/* Match Reason */}
                    {match.match_reason && (
                      <div className="mb-6 animate-in fade-in duration-700 delay-300">
                        <span className="text-sm font-medium mb-2 block">Why This Match?</span>
                        <p className="text-sm text-muted-foreground bg-muted/50 p-3 rounded-lg border border-border/50">
                          {match.match_reason}
                        </p>
                      </div>
                    )}

                    {/* Basic Info */}
                    <div className="mb-6">
                      <span className="text-sm font-medium mb-3 block">Match Details</span>
                      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                        <div className="text-center p-2 rounded-lg bg-muted/30 transition-all duration-200 hover:bg-muted/50">
                          <div className="font-medium">Status</div>
                          <div className="text-muted-foreground capitalize">{match.match_status}</div>
                        </div>
                        <div className="text-center p-2 rounded-lg bg-muted/30 transition-all duration-200 hover:bg-muted/50">
                          <div className="font-medium">Work</div>
                          <div className="text-muted-foreground">{match.work_compatibility?.toFixed(1) || 'N/A'}%</div>
                        </div>
                        <div className="text-center p-2 rounded-lg bg-muted/30 transition-all duration-200 hover:bg-muted/50">
                          <div className="font-medium">Pets</div>
                          <div className="text-muted-foreground">{match.pets_compatibility?.toFixed(1) || 'N/A'}%</div>
                        </div>
                        <div className="text-center p-2 rounded-lg bg-muted/30 transition-all duration-200 hover:bg-muted/50">
                          <div className="font-medium">Created</div>
                          <div className="text-muted-foreground">{formatDate(match.created_at)}</div>
                        </div>
                      </div>
                    </div>

                    {/* Action Buttons */}
                    <div className="flex gap-3">
                      <Button
                        onClick={() => handleAcceptMatch(match.id)}
                        className="flex-1 bg-green-600 hover:bg-green-700 transition-all duration-200 hover:scale-105 active:scale-95 hover:shadow-lg"
                      >
                        <Check className="h-4 w-4 mr-2" />
                        Accept Match
                      </Button>
                      <Button
                        onClick={() => handleDeclineMatch(match.id)}
                        variant="outline"
                        className="flex-1 transition-all duration-200 hover:scale-105 active:scale-95 hover:shadow-lg"
                      >
                        <X className="h-4 w-4 mr-2" />
                        Decline Match
                      </Button>
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          </div>
        )}
      </div>
    </TooltipProvider>
  );
} 