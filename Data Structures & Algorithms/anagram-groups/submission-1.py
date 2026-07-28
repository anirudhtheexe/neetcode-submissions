class Solution:

    def isAnagram(self , string1 , string2):
        hash1 = {}
        hash2 = {}
        if len(string1)!=len(string2):
            return False
        
        for i in range(len(string1)):
            char1 = string1[i]
            char2 = string2[i]

            if char1 not in hash1:
                hash1[char1] = 1
            else:
                hash1[char1] += 1
            
            if char2 not in hash2:
                hash2[char2] = 1
            else:
                hash2[char2]+=1
        
        if hash1==hash2:
            return True
        return False
  
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        #the brute force approach is that we compare everything

        remove_set = set()
        solution_list = []

        while len(strs)!=0:
            testString = strs[0]
            testAnagrams = []
            for string in strs:
                if self.isAnagram(testString , string):
                    testAnagrams.append(string)
                    remove_set.add(string)

            
            solution_list.append(testAnagrams)
            for string in remove_set:
                while string in strs:
                    strs.remove(string)
            remove_set.clear()

        return solution_list





        