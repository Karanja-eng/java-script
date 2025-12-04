

import React, { useState } from 'react';
import { Camera, Heart, Search, User, Home, MessageCircle, Bookmark, MoreHorizontal, Grid, Film, Settings, PlusSquare } from 'lucide-react';

const InstagramPreview = () => {
  const [activeTab, setActiveTab] = useState('home');
  const [likedPosts, setLikedPosts] = useState({});
  const [savedPosts, setSavedPosts] = useState({});
  const [activeGridTab, setActiveGridTab] = useState('posts');
  const [showStoryPreview, setShowStoryPreview] = useState(null);

  const toggleLike = (postId) => {
    setLikedPosts(prev => ({
      ...prev,
      [postId]: !prev[postId]
    }));
  };

  const toggleSave = (postId) => {
    setSavedPosts(prev => ({
      ...prev,
      [postId]: !prev[postId]
    }));
  };

  const stories = [
    { id: 1, username: 'Your Story', hasStory: false, isAdd: true },
    { id: 2, username: 'john_doe', hasStory: true },
    { id: 3, username: 'travel_love', hasStory: true },
    { id: 4, username: 'food_pics', hasStory: true },
    { id: 5, username: 'tech_news', hasStory: true },
    { id: 6, username: 'fitness_guru', hasStory: true },
  ];

  const posts = [
    {
      id: 1,
      username: 'john_doe',
      location: 'New York, NY',
      likes: 1234,
      caption: 'Beautiful day in the city! 🌆 #nyc #city #vibes',
      comments: [
        { username: 'jane_smith', text: 'Amazing view! 😍' },
        { username: 'travel_lover', text: 'Need to visit soon!' }
      ],
      timeAgo: '2 hours ago'
    },
    {
      id: 2,
      username: 'jane_smith',
      location: 'Los Angeles, CA',
      likes: 856,
      caption: 'Beach vibes 🌊 #summer #beach #sunshine',
      comments: [
        { username: 'beach_bum', text: 'Perfect weather!' },
        { username: 'surfer_dude', text: 'Waves looking good 🌊' }
      ],
      timeAgo: '4 hours ago'
    }
  ];

  const gridPosts = Array(12).fill(null).map((_, i) => ({
    id: i + 1,
    type: i % 5 === 0 ? 'video' : 'image',
    likes: Math.floor(Math.random() * 1000) + 100
  }));

  const renderHeader = () => (
    <div className="flex justify-between items-center p-4 border-b">
      <div className="text-xl font-bold">Instagram</div>
      <div className="flex gap-4">
        <PlusSquare className="w-6 h-6" />
        <Heart className="w-6 h-6" />
        <MessageCircle className="w-6 h-6" />
      </div>
    </div>
  );

  const renderStories = () => (
    <div className="border-b">
      <div className="flex overflow-x-auto p-4 gap-4 no-scrollbar">
        {stories.map((story) => (
          <div key={story.id} className="flex flex-col items-center flex-shrink-0">
            <div 
              className={`w-16 h-16 rounded-full flex items-center justify-center mb-1
                ${story.hasStory ? 'bg-gradient-to-tr from-yellow-400 to-pink-600 p-[2px]' : ''}`}
              onClick={() => story.hasStory && setShowStoryPreview(story)}
            >
              <div className="bg-white rounded-full p-[2px]">
                <div className={`w-14 h-14 rounded-full bg-gray-200 flex items-center justify-center`}>
                  {story.isAdd && <PlusSquare className="w-6 h-6" />}
                </div>
              </div>
            </div>
            <span className="text-xs truncate w-16 text-center">{story.username}</span>
          </div>
        ))}
      </div>
    </div>
  );

  const renderPost = (post) => (
    <div key={post.id} className="border-b pb-4 mb-4">
      <div className="flex items-center justify-between px-4 py-2">
        <div className="flex items-center">
          <div className="w-8 h-8 rounded-full bg-gray-200 mr-2"></div>
          <div>
            <div className="font-semibold">{post.username}</div>
            <div className="text-xs text-gray-500">{post.location}</div>
          </div>
        </div>
        <MoreHorizontal className="w-5 h-5 text-gray-500" />
      </div>
      
      <div className="bg-gray-100 w-full aspect-square"></div>
      
      <div className="px-4 pt-2">
        <div className="flex justify-between items-center py-2">
          <div className="flex gap-4">
            <Heart 
              className="w-6 h-6 cursor-pointer transition-transform active:scale-125" 
              fill={likedPosts[post.id] ? 'red' : 'none'}
              color={likedPosts[post.id] ? 'red' : 'black'}
              onClick={() => toggleLike(post.id)}
            />
            <MessageCircle className="w-6 h-6" />
          </div>
          <Bookmark 
            className="w-6 h-6 cursor-pointer"
            fill={savedPosts[post.id] ? 'black' : 'none'}
            onClick={() => toggleSave(post.id)}
          />
        </div>
        
        <div className="font-semibold">{post.likes.toLocaleString()} likes</div>
        <div className="mt-1">
          <span className="font-semibold mr-2">{post.username}</span>
          {post.caption}
        </div>
        <div className="mt-2">
          {post.comments.map((comment, i) => (
            <div key={i} className="text-sm mt-1">
              <span className="font-semibold mr-2">{comment.username}</span>
              {comment.text}
            </div>
          ))}
        </div>
        <div className="text-gray-500 mt-1">
          View all {post.comments.length} comments
        </div>
        <div className="text-xs text-gray-400 mt-1">{post.timeAgo}</div>
      </div>
    </div>
  );

  const renderFeed = () => (
    <div className="overflow-auto">
      {renderStories()}
      {posts.map(renderPost)}
    </div>
  );

  const renderProfileGrid = () => (
    <div className="flex flex-col flex-1">
      <div className="flex border-t">
        <button 
          className={`flex-1 p-4 ${activeGridTab === 'posts' ? 'border-b-2 border-black' : ''}`}
          onClick={() => setActiveGridTab('posts')}
        >
          <Grid className="w-6 h-6 mx-auto" />
        </button>
        <button 
          className={`flex-1 p-4 ${activeGridTab === 'reels' ? 'border-b-2 border-black' : ''}`}
          onClick={() => setActiveGridTab('reels')}
        >
          <Film className="w-6 h-6 mx-auto" />
        </button>
        <button 
          className={`flex-1 p-4 ${activeGridTab === 'tagged' ? 'border-b-2 border-black' : ''}`}
          onClick={() => setActiveGridTab('tagged')}
        >
          <User className="w-6 h-6 mx-auto" />
        </button>
      </div>
      <div className="grid grid-cols-3 gap-[2px] bg-gray-200">
        {gridPosts.map(post => (
          <div key={post.id} className="relative aspect-square bg-gray-100 flex items-center justify-center">
            {post.type === 'video' && (
              <Film className="w-6 h-6 absolute top-2 right-2 text-white" />
            )}
          </div>
        ))}
      </div>
    </div>
  );

  const renderProfile = () => (
    <div className="flex flex-col h-full">
      <div className="p-4">
        <div className="flex items-center justify-between mb-4">
          <div className="text-xl font-semibold">username</div>
          <div className="flex gap-4">
            <PlusSquare className="w-6 h-6" />
            <Settings className="w-6 h-6" />
          </div>
        </div>
        <div className="flex items-center mb-4">
          <div className="w-20 h-20 rounded-full bg-gray-200"></div>
          <div className="flex-1 flex justify-around ml-4">
            <div className="text-center">
              <div className="font-bold">150</div>
              <div className="text-sm text-gray-500">Posts</div>
            </div>
            <div className="text-center">
              <div className="font-bold">2.5k</div>
              <div className="text-sm text-gray-500">Followers</div>
            </div>
            <div className="text-center">
              <div className="font-bold">1.2k</div>
              <div className="text-sm text-gray-500">Following</div>
            </div>
          </div>
        </div>
        <div className="mb-4">
          <div className="font-semibold">Display Name</div>
          <div className="text-sm">Bio goes here 🌟</div>
          <div className="text-sm text-blue-900">www.website.com</div>
        </div>
        <button className="w-full py-1.5 px-4 bg-gray-100 rounded-lg font-semibold">
          Edit Profile
        </button>
      </div>
      {renderProfileGrid()}
    </div>
  );

  const renderStoryPreview = () => (
    <div className="absolute inset-0 bg-black z-10 flex items-center justify-center">
      <div className="relative w-full h-full">
        <div className="absolute top-4 right-4 z-20">
          <button 
            className="text-white"
            onClick={() => setShowStoryPreview(null)}
          >
            Close
          </button>
        </div>
        <div className="h-1 bg-gray-700 absolute top-0 left-0 right-0">
          <div className="h-full bg-white w-1/3"></div>
        </div>
        <div className="flex items-center p-4">
          <div className="w-8 h-8 rounded-full bg-gray-200 mr-2"></div>
          <div className="text-white">{showStoryPreview?.username}</div>
        </div>
        <div className="absolute inset-0 flex items-center justify-center">
          <div className="text-white text-lg">Story Content</div>
        </div>
      </div>
    </div>
  );

  const renderBottomNav = () => (
    <div className="flex justify-around items-center py-3 border-t bg-white">
      <Home 
        className={`w-6 h-6 ${activeTab === 'home' ? 'text-black' : 'text-gray-400'}`}
        onClick={() => setActiveTab('home')}
      />
      <Search 
        className={`w-6 h-6 ${activeTab === 'search' ? 'text-black' : 'text-gray-400'}`}
        onClick={() => setActiveTab('search')}
      />
      <Camera 
        className={`w-6 h-6 ${activeTab === 'post' ? 'text-black' : 'text-gray-400'}`}
        onClick={() => setActiveTab('post')}
      />
      <User 
        className={`w-6 h-6 ${activeTab === 'profile' ? 'text-black' : 'text-gray-400'}`}
        onClick={() => setActiveTab('profile')}
      />
    </div>
  );

  return (
    <div className="w-full max-w-md mx-auto h-[600px] border rounded-xl overflow-hidden flex flex-col bg-white relative">
      {showStoryPreview && renderStoryPreview()}
      {renderHeader()}
      <div className="flex-1 overflow-auto">
        {activeTab === 'home' && renderFeed()}
        {activeTab === 'search' && (
          <div className="p-4">
            <div className="relative mb-4">
              <Search className="w-5 h-5 absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400" />
              <input
                type="text"
                placeholder="Search"
                className="w-full p-2 pl-10 bg-gray-100 rounded-lg"
              />
            </div>
            <div className="grid grid-cols-3 gap-1">
              {Array(15).fill(null).map((_, i) => (
                <div key={i} className="aspect-square bg-gray-100"></div>
              ))}
            </div>
          </div>
        )}
        {activeTab === 'post' && (
          <div className="flex flex-col h-full">
            <div className="p-4 border-b">
              <div className="text-lg font-semibold">New Post</div>
            </div>
            <div className="flex-1 flex items-center justify-center flex-col gap-4 p-4">
              <Camera className="w-20 h-20 text-gray-300" />
              <button className="px-4 py-2 bg-blue-500 text-white rounded-lg">
                Choose Photo
              </button>
            </div>
          </div>
        )}
        {activeTab === 'profile' && renderProfile()}
      </div>
      {renderBottomNav()}
    </div>
  );
};

export default InstagramPreview;